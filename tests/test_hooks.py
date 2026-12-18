"""在一次性本地仓库中测试钩子，不连接远端，不继承开发机的身份或签名配置。"""

import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


HOOKS = Path(__file__).resolve().parents[1] / ".githooks"
SUBJECT = "test(hooks): 校验提交策略"


class HookTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.env = {k: os.environ[k] for k in ("PATH", "LANG", "LC_ALL") if k in os.environ}
        self.env["HOME"] = tmp.name
        self.env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
        self.init_repo("sha256")

    def cmd(self, *args, data=None, error=None, **env):
        p = subprocess.run(
            args, cwd=self.repo, env={**self.env, **env}, input=data,
            capture_output=True, text=True,
        )
        if error is None:
            self.assertEqual(p.returncode, 0, p.stderr)
        else:
            self.assertNotEqual(p.returncode, 0, args)
            self.assertIn(error, p.stderr)
        return p.stdout.strip()

    def init_repo(self, fmt):
        self.repo = self.root / fmt
        self.repo.mkdir()
        self.cmd("git", "init", "-q", "--initial-branch=work", f"--object-format={fmt}")
        self.cmd("git", "config", "core.hooksPath", ".githooks")
        self.cmd("git", "config", "user.name", "Fixture")
        self.cmd("git", "config", "user.email", "fixture@example.invalid")
        shutil.copytree(HOOKS, self.repo / ".githooks")
        key = self.root / f"fixture-{fmt}"
        self.cmd("ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", key)
        self.cmd("git", "config", "gpg.format", "ssh")
        self.cmd("git", "config", "user.signingkey", key.with_suffix(".pub"))
        self.sign = f"-S{key}"

    def commit(self, subject=SUBJECT, **kwargs):
        self.cmd("git", "commit", "-q", "--allow-empty", self.sign, "-m", subject, **kwargs)
        return self.cmd("git", "rev-parse", "HEAD")

    def push(self, oid, old=None, branch="work", error=None):
        line = f"refs/heads/work {oid} refs/heads/{branch} {old or '0' * len(oid)}\n"
        self.cmd(".githooks/pre-push", "origin", "unused", data=line, error=error)

    def test_identities_and_messages(self):
        self.commit("docs: 更新协作说明\n\n说明中提到 Copilot 并非署名。")
        for name in ("Claude Code", "Copilot", "ChatGPT", "Codex", "Gemini", "Cursor"):
            with self.subTest(name=name):
                self.commit(GIT_AUTHOR_NAME=name, error="禁用署名")
                self.commit(GIT_COMMITTER_NAME=name, error="禁用署名")
        self.commit(GIT_AUTHOR_EMAIL="test@" + "anthropic.com", error="禁用署名")
        self.commit(SUBJECT + "\n\nCo-Authored-By: Fixture <other@example.invalid>",
                    error="共同作者")
        self.commit(SUBJECT + "\n\nhttps://claude.com/" + "claude-code/session/test",
                    error="会话链接")

    def test_push_ranges(self):
        for fmt in ("sha256", "sha1"):
            with self.subTest(fmt=fmt):
                if fmt == "sha1":
                    self.init_repo(fmt)
                base = self.commit()
                self.cmd("git", "update-ref", "refs/remotes/origin/main", base)
                tip = self.commit()
                zero = "0" * len(tip)
                self.push(tip)
                self.push(tip, base)
                self.push(base, base)
                self.push(zero, tip)
                self.push(tip, base, "main", "禁止直接")
                self.push(zero, tip, "main", "禁止直接")
                self.push(tip, "1" * len(tip), error="无法读取提交范围")

    def test_check_all_commits(self):
        base = self.commit()
        # 用 Git 底层命令构造隔离测试数据，确认非末尾提交也会被检查。
        tree = self.cmd("git", "rev-parse", "HEAD^{tree}")
        bad = self.cmd("git", "commit-tree", self.sign, "-p", base, tree, data=SUBJECT,
                       GIT_COMMITTER_NAME="Copilot")
        self.cmd("git", "update-ref", "HEAD", bad)
        self.push(self.commit(), base, error="禁用署名")

    def test_title_is_checked_at_commit_and_push(self):
        base = self.commit("feat(ui)!: 调整确认流程")
        self.commit("invalid subject", error="Conventional Commits")
        self.commit("fix:  多余空格", error="Conventional Commits")
        tree = self.cmd("git", "rev-parse", "HEAD^{tree}")
        bad = self.cmd("git", "commit-tree", self.sign, "-p", base, tree, data="invalid")
        self.push(bad, base, error="Conventional Commits")

    def test_signed_range_and_trust(self):
        base = self.commit()
        self.cmd("git", "update-ref", "refs/remotes/origin/main", base)
        self.cmd("git", "commit", "--no-gpg-sign", "--allow-empty", "-m", SUBJECT)
        unsigned = self.cmd("git", "rev-parse", "HEAD")
        self.push(unsigned, base, error="未签名")
        tip = self.commit()
        self.push(tip, error="未签名")
        self.push(tip, unsigned)
        # 当开发分支同步默认分支后，不重复验签已在默认分支的历史。
        self.cmd("git", "update-ref", "refs/remotes/origin/main", unsigned)
        self.push(tip, base)
        # 已配置的信任清单不应被本地公钥覆盖。
        allowed = self.root / "allowed_signers"
        allowed.touch()
        self.cmd("git", "config", "gpg.ssh.allowedSignersFile", allowed)
        self.push(tip, unsigned, error="验签失败")
        allowed.write_text("fixture " + (self.root / "fixture-sha256.pub").read_text())
        self.push(tip, unsigned)


if __name__ == "__main__":
    unittest.main()
