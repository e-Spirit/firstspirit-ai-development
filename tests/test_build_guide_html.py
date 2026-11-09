import importlib.util
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build_guide_html", HERE / "scripts" / "build-guide-html.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

MD = """# A title

Intro with `code` and **bold `with code` inside** and a [link](https://example.org/x).

## 1. First step (optional)

**Goal.** Do a thing.

1. **Build.** Paste this.
   > Paste this,
   > wrapped in the source.
   >
   > Second paragraph.

   *See:* a thing with a <tag>.

2. **By hand.** Run it.
   ```bash
   echo hi
   ```

**Done when** it is done.

**If stuck.**
- A symptom: its fix.
- Another: then paste:

  > Nested prompt.

## What you have now

Done.
"""


class ParseTests(unittest.TestCase):
    def test_structure(self):
        blocks = mod.parse(MD.splitlines())
        kinds = [b[0] for b in blocks]
        self.assertEqual(kinds, ["h1", "p", "h2", "p", "ol", "p", "p", "ul", "h2", "p"])

    def test_list_survives_blank_lines_between_items(self):
        ol = [b for b in mod.parse(MD.splitlines()) if b[0] == "ol"][0]
        self.assertEqual(len(ol[1]), 2)
        self.assertEqual([b[0] for b in ol[1][0]], ["p", "quote", "p"])
        self.assertEqual([b[0] for b in ol[1][1]], ["p", "code"])

    def test_quote_reflow_keeps_paragraphs(self):
        q = mod.parse(MD.splitlines())[4][1][0][1]
        self.assertEqual(q[1], "Paste this, wrapped in the source.\n\nSecond paragraph.")

    def test_quote_hard_break(self):
        blocks = mod.parse(["> one  ", "> two", "> three"])
        self.assertEqual(blocks[0][1], "one\ntwo three")

    def test_list_item_holds_nested_quote(self):
        ul = [b for b in mod.parse(MD.splitlines()) if b[0] == "ul"][0]
        self.assertEqual(ul[1][1][1], ("quote", "Nested prompt."))

    def test_inline(self):
        out = mod.inline("x `a<b` **bold `c` too** [t](u) <tag> *em*")
        self.assertIn("<code>a&lt;b</code>", out)
        self.assertIn("<strong>bold <code>c</code> too</strong>", out)
        self.assertIn('<a href="u">t</a>', out)
        self.assertIn("&lt;tag&gt;", out)
        self.assertIn("<em>em</em>", out)
        self.assertNotIn("**", out)


class BuildTests(unittest.TestCase):
    def test_page(self):
        page = mod.build(MD, "T.md")
        self.assertIn("<title>A title</title>", page)
        self.assertEqual(page.count('<details class="g-step"'), 1)
        self.assertIn('id="step-1"', page)
        self.assertIn('<h2 class="g-title">First step</h2><span class="g-opt">optional</span>', page)
        self.assertIn('<ol class="g-tasks"><li class="g-lane-build"><p><span class="g-lane">Build</span>Paste this.</p>', page)
        self.assertIn('<li class="g-lane-hand">', page)
        self.assertIn('class="g-code g-prompt"', page)
        self.assertIn('<p class="g-see-line"><em>See:</em> a thing with a &lt;tag&gt;.</p>', page)
        self.assertIn("<pre>echo hi</pre>", page)
        self.assertIn('<div class="g-check"><p><strong>Done when</strong> it is done.</p></div>', page)
        self.assertIn('<ul class="g-stuck">', page)
        self.assertIn('<section class="g-plain"><h2>What you have now</h2>', page)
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




class TimeAndTable(unittest.TestCase):
    MD = """# T

## 1. Step

**Time.** About 12 minutes. The workshop measured 10.

**Goal.** G.

1. **Build.** Do.

*While it runs:* read something.

**Done when** done.

## Parts

| Guide | Time |
|---|---|
| A | 2 h |
| B | 1 h |
"""

    def test_time_badge_and_note(self):
        page = mod.build(self.MD, "T.md")
        self.assertIn('<span class="g-time">About 12 minutes</span>', page)
        self.assertIn('<p class="g-time-note">The workshop measured 10.</p>', page)
        self.assertIn('<p class="g-wait">', page)

    def test_table(self):
        blocks = mod.parse(self.MD.splitlines())
        table = [b for b in blocks if b[0] == "table"][0]
        self.assertEqual(table[1], [["Guide", "Time"], ["A", "2 h"], ["B", "1 h"]])
        page = mod.build(self.MD, "T.md")
        self.assertIn("<th>Guide</th>", page)
        self.assertIn("<td>2 h</td>", page)


if __name__ == "__main__":
    unittest.main()
