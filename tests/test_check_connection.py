import importlib.util, os, pathlib, shutil, subprocess, tempfile, unittest

SPEC = importlib.util.spec_from_file_location(
    "check_connection", pathlib.Path(__file__).resolve().parent.parent / "scripts" / "check-connection.py")
cc = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(cc)


class ReadFile(unittest.TestCase):
    def read(self, text):
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d) / "c.env"
            f.write_text(text, encoding="utf-8")
            return cc.read_file(f)

    def test_plain_and_quoted(self):
        values, trailing = self.read("A='x'\nB=\"y\"\nC=z\n# note\n")
        self.assertEqual(values, {"A": "x", "B": "y", "C": "z"})
        self.assertEqual(trailing, set())

    def test_comment_after_value_is_flagged_and_stripped(self):
        values, trailing = self.read("ID='123456'  # my project\nU=bob #x\n")
        self.assertEqual(values["ID"], "123456")
        self.assertEqual(values["U"], "bob")
        self.assertEqual(trailing, {"ID", "U"})

    def test_hash_inside_a_password_is_kept(self):
        values, trailing = self.read("P='pa#ss'\nQ=a#b\n")
        self.assertEqual(values, {"P": "pa#ss", "Q": "a#b"})
        self.assertEqual(trailing, set())


class Locate(unittest.TestCase):
    def test_argument_beats_variable(self):
        os.environ["FS_CONNECTION_FILE"] = "/somewhere/else.env"
        try:
            self.assertEqual(cc.locate("/x.env")[0], pathlib.Path("/x.env"))
            self.assertEqual(cc.locate()[0], pathlib.Path("/somewhere/else.env"))
        finally:
            del os.environ["FS_CONNECTION_FILE"]

    def test_default_is_relative_to_the_script(self):
        os.environ.pop("FS_CONNECTION_FILE", None)
        path, why = cc.locate()
        if "repository root" in why:
            self.assertEqual(path, cc.ROOT / "connection.env")


@unittest.skipUnless(shutil.which("git"), "git not installed")
class GitStatus(unittest.TestCase):
    def repo(self, d):
        env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull, HOME=d)
        subprocess.run(["git", "-C", d, "init", "-q"], check=True, env=env)
        subprocess.run(["git", "-C", d, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty",
                        "-m", "init"], check=True, env=env)
        f = pathlib.Path(d) / "connection.env"
        f.write_text("FS_STAGE='development'\n", encoding="utf-8")
        return f, env

    def test_not_ignored_ignored_tracked(self):
        with tempfile.TemporaryDirectory() as d:
            d = str(pathlib.Path(d).resolve())
            f, env = self.repo(d)
            self.assertEqual(cc.git_status(f), "not ignored")
            (pathlib.Path(d) / ".gitignore").write_text("connection.env\n", encoding="utf-8")
            self.assertEqual(cc.git_status(f), "ignored")
            subprocess.run(["git", "-C", d, "add", "-f", "connection.env"], check=True, env=env)
            self.assertEqual(cc.git_status(f), "tracked")

    def test_outside_a_repository_is_none(self):
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d) / "connection.env"
            f.write_text("A=b\n", encoding="utf-8")
            if subprocess.run(["git", "-C", d, "rev-parse", "--is-inside-work-tree"], capture_output=True).returncode == 0:
                self.skipTest("the temp folder lies inside a Git working tree")
            self.assertIsNone(cc.git_status(f))


class ResolvePassword(unittest.TestCase):
    """The store command is replaced by a stand-in: no test touches a real password store."""

    def run_with(self, values, returncode=0, stdout="s3cret\n", exc=None):
        calls = []
        def fake(cmd, **kw):
            calls.append(cmd)
            if exc: raise exc
            return subprocess.CompletedProcess(cmd, returncode, stdout, "")
        real = cc.subprocess.run
        cc.subprocess.run = fake
        try:
            return cc.resolve_password(values), calls
        finally:
            cc.subprocess.run = real

    def test_nothing_to_do(self):
        v = {"FS_USERNAME": "u", "FS_PASSWORD": "p", "FS_PASSWORD_SOURCE": "keychain:x"}
        problem, calls = self.run_with(v)
        self.assertIsNone(problem); self.assertEqual(calls, []); self.assertEqual(v["FS_PASSWORD"], "p")
        problem, calls = self.run_with({"FS_USERNAME": "u"})
        self.assertIsNone(problem); self.assertEqual(calls, [])

    def test_lookup_fills_the_password(self):
        v = {"FS_USERNAME": "u", "FS_PASSWORD_SOURCE": "keychain:fs-dev"}
        problem, calls = self.run_with(v)
        self.assertIsNone(problem)
        self.assertEqual(v["FS_PASSWORD"], "s3cret")
        self.assertIn("fs-dev", calls[0]); self.assertIn("u", calls[0])

    def test_bad_names_never_reach_a_command(self):
        for source in ("cmd:echo x", "keychain:", "keychain:-w", "keychain:a b", "keychain:a;b", "keychain:$(x)"):
            v = {"FS_USERNAME": "u", "FS_PASSWORD_SOURCE": source}
            problem, calls = self.run_with(v)
            self.assertTrue(problem, source); self.assertEqual(calls, [], source); self.assertNotIn("FS_PASSWORD", v)

    def test_missing_entry_tool_or_user(self):
        v = {"FS_USERNAME": "u", "FS_PASSWORD_SOURCE": "keychain:x"}
        problem, _ = self.run_with(dict(v), returncode=44, stdout="")
        self.assertIn("no entry", problem); self.assertNotIn("s3cret", problem)
        problem, _ = self.run_with(dict(v), exc=FileNotFoundError())
        self.assertIn("not installed", problem)
        problem, calls = self.run_with({"FS_PASSWORD_SOURCE": "keychain:x"})
        self.assertIn("FS_USERNAME", problem); self.assertEqual(calls, [])


if __name__ == "__main__":
    unittest.main()
