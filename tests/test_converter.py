import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from export_wp_to_markdown import html_to_markdown, plain_text, yaml_quote  # noqa: E402


class ConverterTests(unittest.TestCase):
    def test_headings_and_paragraphs(self):
        md = html_to_markdown('<h2 class="x">Title</h2>\n\n<p>Hello <em>there</em> and <strong>you</strong>.</p>')
        self.assertEqual(md, "## Title\n\nHello *there* and **you**.\n")

    def test_links_and_entities(self):
        md = html_to_markdown('<p>It&#8217;s <a href="https://example.com">a link</a> &amp; more</p>')
        self.assertEqual(md, "It\u2019s [a link](https://example.com) & more\n")

    def test_lists(self):
        md = html_to_markdown("<ul><li>One</li>\n<li>Two</li></ul><ol><li>A</li><li>B</li></ol>")
        self.assertEqual(md, "- One\n- Two\n\n1. A\n2. B\n")

    def test_plain_text_and_yaml(self):
        self.assertEqual(plain_text("A &amp; <b>B</b>"), "A & B")
        self.assertEqual(yaml_quote('say "hi"'), '"say \\"hi\\""')


if __name__ == "__main__":
    unittest.main()
