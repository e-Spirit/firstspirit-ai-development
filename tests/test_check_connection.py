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


FAKE_STORE = """#!/bin/sh
# Stand-in for `security` (macOS) and `secret-tool` (Linux): knows one entry, logs every call.
echo "$0 $*" >> "$FAKE_STORE_LOG"
case " $* " in *" fs-dev "*) ;; *) exit 44 ;; esac
case " $* " in *" bob "*) ;; *) exit 44 ;; esac
# `security … -g` writes the password line to stderr, as hex when it holds a quote; `secret-tool` prints the value.
case "$0" in
  */security) echo 'keychain: "login"'; echo 'password: 0x73336372247420227822  "s3cr$t "x""' >&2 ;;  # secret-scan: ignore (a test value)
  *) printf 's3cr$t "x"\\n' ;;
esac
"""


@unittest.skipUnless(shutil.which("bash"), "the connection reader needs bash")
class Connection(unittest.TestCase):
    """The real reader (scripts/fs-connection.sh) with a stand-in for the store command: no test touches a real password store."""

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        d = pathlib.Path(self.dir.name)
        (d / "bin").mkdir()
        for name in ("security", "secret-tool"):
            f = d / "bin" / name
            f.write_text(FAKE_STORE, encoding="utf-8")
            f.chmod(0o755)
        self.log = d / "calls.log"
        self.env = {"PATH": str(d / "bin") + os.pathsep + os.environ["PATH"], "FAKE_STORE_LOG": str(self.log)}

    def tearDown(self):
        self.dir.cleanup()

    def file(self, text):
        f = pathlib.Path(self.dir.name) / "c.env"
        f.write_text(text, encoding="utf-8")
        return f

    def calls(self):
        return self.log.read_text(encoding="utf-8") if self.log.exists() else ""

    def test_reader_is_the_shared_file(self):
        self.assertTrue(cc.READER.is_file())

    def test_file_values_and_nothing_executed(self):
        marker = pathlib.Path(self.dir.name) / "ran"
        f = self.file("FS_USERNAME='bob'\nFS_PASSWORD='p$a ss'\nexport FS_STAGE=development # note\n"
                      f"FS_X[$(touch {marker})]=1\nOTHER=x\nFS_Y=$(touch {marker})\n")
        values, problem = cc.connection(f, env=self.env)
        self.assertIsNone(problem)
        self.assertEqual(values["FS_PASSWORD"], "p$a ss")
        self.assertEqual(values["FS_STAGE"], "development")
        self.assertNotIn("OTHER", values)
        self.assertFalse(marker.exists())
        self.assertEqual(self.calls(), "")

    def test_environment_does_not_leak_into_a_file_read(self):
        f = self.file("FS_USERNAME='bob'\n")
        values, _ = cc.connection(f, env={**self.env, "FS_PASSWORD": "from-env", "FS_STAGE": "production"})  # secret-scan: ignore (a test value)
        self.assertNotIn("FS_STAGE", values)
        self.assertFalse(values.get("FS_PASSWORD"))

    def test_password_from_the_store(self):
        f = self.file("FS_USERNAME='bob'\nFS_PASSWORD_SOURCE='keychain:fs-dev'\n")
        values, problem = cc.connection(f, env=self.env)
        self.assertIsNone(problem)
        self.assertEqual(values["FS_PASSWORD"], 's3cr$t "x"')
        self.assertIn("fs-dev", self.calls())

    def test_password_in_the_file_wins(self):
        f = self.file("FS_USERNAME='bob'\nFS_PASSWORD='plain'\nFS_PASSWORD_SOURCE='keychain:fs-dev'\n")
        values, _ = cc.connection(f, env=self.env)
        self.assertEqual(values["FS_PASSWORD"], "plain")
        self.assertEqual(self.calls(), "")

    def test_bad_names_never_reach_a_command(self):
        for source in ("cmd:echo x", "keychain:", "keychain:-w", "keychain:a b", "keychain:a;b", "keychain:$(x)"):
            f = self.file(f"FS_USERNAME='bob'\nFS_PASSWORD_SOURCE='{source}'\n")
            values, problem = cc.connection(f, env=self.env)
            self.assertTrue(problem, source)
            self.assertEqual(values, {}, source)
        self.assertEqual(self.calls(), "")

    def test_missing_entry_and_missing_user(self):
        values, problem = cc.connection(self.file("FS_USERNAME='bob'\nFS_PASSWORD_SOURCE='keychain:nope'\n"), env=self.env)
        self.assertIn("no entry", problem)
        self.assertNotIn("s3cr", problem)
        values, problem = cc.connection(self.file("FS_PASSWORD_SOURCE='keychain:fs-dev'\n"), env=self.env)
        self.assertIn("FS_USERNAME", problem)

    def test_environment_mode(self):
        values, problem = cc.connection(env={**self.env, "FS_USERNAME": "bob", "FS_PASSWORD_SOURCE": "keychain:fs-dev", "FS_STAGE": "development"})
        self.assertIsNone(problem)
        self.assertEqual(values["FS_PASSWORD"], 's3cr$t "x"')
        self.assertEqual(values["FS_STAGE"], "development")

    def test_missing_file(self):
        values, problem = cc.connection(pathlib.Path(self.dir.name) / "nope.env", env=self.env)
        self.assertIn("not found", problem)


if __name__ == "__main__":
    unittest.main()
