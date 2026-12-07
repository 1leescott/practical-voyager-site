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

    def test_figure_caption_on_its_own_line(self):
        md = html_to_markdown(
            '<p>Before.</p><figure class="wp-block-image size-large"><img src="https://example.com/a.jpg" alt="A plan"/>'
            "<figcaption>A caption.</figcaption></figure><p>After.</p>"
        )
        self.assertEqual(md, "Before.\n\n![A plan](https://example.com/a.jpg)\n\n*A caption.*\n\nAfter.\n")

    def test_two_figures_are_separate_paragraphs(self):
        md = html_to_markdown(
            '<figure><img src="https://example.com/1.jpg" alt="One"/><figcaption>First.</figcaption></figure>'
            '<figure><img src="https://example.com/2.jpg" alt="Two"/><figcaption>Second.</figcaption></figure>'
        )
        self.assertEqual(
            md,
            "![One](https://example.com/1.jpg)\n\n*First.*\n\n![Two](https://example.com/2.jpg)\n\n*Second.*\n",
        )

    def test_strip_link_keeps_text_and_drops_link(self):
        source = '<p>Booked with a <a href="https://example.com/private-person/">travel agent</a> and <a href="https://ok.example/">a site</a>.</p>'
        md = html_to_markdown(source, strip_links=["example.com/private-person"])
        self.assertEqual(md, "Booked with a travel agent and [a site](https://ok.example/).\n")

    def test_plain_text_and_yaml(self):
        self.assertEqual(plain_text("A &amp; <b>B</b>"), "A & B")
        self.assertEqual(yaml_quote('say "hi"'), '"say \\"hi\\""')


if __name__ == "__main__":
    unittest.main()
