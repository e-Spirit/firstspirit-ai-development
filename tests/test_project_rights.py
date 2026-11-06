import importlib.util, pathlib, unittest

SPEC = importlib.util.spec_from_file_location(
    "project_rights", pathlib.Path(__file__).resolve().parent.parent / "scripts" / "project-rights.py")
pr = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pr)


class BaseUrl(unittest.TestCase):
    def test_https_default_port(self):
        self.assertEqual(pr.split_base_url("https://fs.example.com/rest/v1"), ("https", "fs.example.com", "443"))

    def test_http_with_port(self):
        self.assertEqual(pr.split_base_url("http://localhost:8000/rest/v1"), ("http", "localhost", "8000"))

    def test_garbage(self):
        with self.assertRaises(SystemExit): pr.split_base_url("fs.example.com")


class Policy(unittest.TestCase):
    def test_groups_filled_in(self):
        pol = pr.render_policy("Developers", "ProjectAdmins")
        self.assertEqual(pol["groups"], {"developer": ["Developers"], "projectAdmin": ["ProjectAdmins"]})
        self.assertIn("ALL", pol["permissions"]["developer"]["design"])
        self.assertIn("CAN_RELEASE", pol["permissions"]["developer"]["content"])
        self.assertEqual(len(pol["workflows"]), 3)
        self.assertNotIn("profiles", pol)
        self.assertNotIn("@GROUP@", str(pol))

    def test_no_admin_group_drops_the_role(self):
        pol = pr.render_policy("Developers", None)
        self.assertEqual(list(pol["groups"]), ["developer"])
        self.assertNotIn("projectAdmin", pol["permissions"])
        self.assertTrue(all(w["roles"] == ["developer"] for w in pol["workflows"]))

    def test_reader_is_see_and_read_only(self):
        pol = pr.render_policy("Developers", None, reader=True)
        self.assertEqual(pol["permissions"]["developer"], {"content": ["CAN_SEE", "CAN_READ"], "design": ["CAN_SEE", "CAN_READ"]})
        self.assertEqual(pol["workflows"], [])

    def test_no_workflows(self):
        self.assertEqual(pr.render_policy("Developers", None, workflows=False)["workflows"], [])

    def test_protected_group_refused(self):
        for name in ("Everyone", "Administrators", "Administrators (Services)"):
            with self.assertRaises(SystemExit): pr.render_policy(name, None)


if __name__ == "__main__":
    unittest.main()
