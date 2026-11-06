import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build_guide_html", HERE / "scripts" / "build-guide-html.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

MD = """# A title

Intro with `code` and **bold `with code` inside** and a [link](https://example.org/x).

## 1. First step

**Goal.** Do a thing.

> Paste this,
> wrapped in the source.
>
> Second paragraph.

```bash
echo hi
```

**You should see** a thing.

**If stuck.**
- A symptom: its fix with a <tag> to escape.
- Another: then paste:

  > Nested prompt.

## What you have now

Done.
"""


class ParseTests(unittest.TestCase):
    def test_structure(self):
        blocks = mod.parse(MD.splitlines())
        kinds = [b[0] for b in blocks]
        self.assertEqual(kinds, ["h1", "p", "h2", "p", "quote", "code", "p", "p", "ul", "h2", "p"])

    def test_quote_reflow_keeps_paragraphs(self):
        q = [b for b in mod.parse(MD.splitlines()) if b[0] == "quote"][0]
        self.assertEqual(q[1], "Paste this, wrapped in the source.\n\nSecond paragraph.")

    def test_list_item_holds_nested_quote(self):
        ul = [b for b in mod.parse(MD.splitlines()) if b[0] == "ul"][0]
        self.assertEqual(len(ul[1]), 2)
        self.assertEqual([b[0] for b in ul[1][1]], ["p", "quote"])
        self.assertEqual(ul[1][1][1][1], "Nested prompt.")

    def test_inline(self):
        out = mod.inline("x `a<b` **bold `c` too** [t](u) <tag>")
        self.assertIn("<code>a&lt;b</code>", out)
        self.assertIn("<strong>bold <code>c</code> too</strong>", out)
        self.assertIn('<a href="u">t</a>', out)
        self.assertIn("&lt;tag&gt;", out)
        self.assertNotIn("**", out)


class BuildTests(unittest.TestCase):
    def test_page(self):
        page = mod.build(MD, "T.md")
        self.assertIn("<title>A title</title>", page)
        self.assertEqual(page.count('<details class="g-step"'), 1)
        self.assertIn('id="step-1"', page)
        self.assertIn('class="g-code g-prompt"', page)
        self.assertIn("<pre>echo hi</pre>", page)
        self.assertIn('<ul class="g-stuck">', page)
        self.assertIn('<div class="g-see">', page)
        self.assertIn('<section class="g-plain"><h2>What you have now</h2>', page)
        self.assertIn("&lt;tag&gt;", page)
        self.assertNotIn("**", page.split("<script>")[0])

    def test_check_mode(self):
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "G.md"
            src.write_text(MD, encoding="utf-8")
            self.assertEqual(mod.main(["--check", str(src)]), 1)
            self.assertEqual(mod.main([str(src)]), 0)
            self.assertEqual(mod.main(["--check", str(src)]), 0)
            src.write_text(MD + "\nMore.\n", encoding="utf-8")
            self.assertEqual(mod.main(["--check", str(src)]), 1)


if __name__ == "__main__":
    unittest.main()
