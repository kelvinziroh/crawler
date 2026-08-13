import unittest
from crawl import normalize_url, get_heading_from_html, get_paragraph_from_html

class TestNormalizeURL(unittest.TestCase):
    def test_secure_protocol(self):
        actual = normalize_url("https://www.boot.dev/blog/path/")
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_secure_protocol_without_home_path(self):
        actual = normalize_url("https://www.boot.dev/blog/path")
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_unsecure_protocol(self):
        actual = normalize_url("http://www.boot.dev/blog/path/")
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_unsecure_protocol_without_home_path(self):
        actual = normalize_url("http://www.boot.dev/blog/path")
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_no_protocol(self):
        actual = normalize_url("www.boot.dev/blog/path/")
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_no_protocol_without_home_path(self):
        actual = normalize_url("www.boot.dev/blog/path")
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)



class TestCaptureElements(unittest.TestCase):
    def test_heading_one(self):
        actual = get_heading_from_html("<h1>html rocks-ish!</h1>")
        expected = "html rocks-ish!"
        self.assertEqual(actual, expected)

    def test_heading_two(self):
        actual = get_heading_from_html("<h2>html still rocks-ish!</h2>")
        expected = "html still rocks-ish!"
        self.assertEqual(actual, expected)

    def test_heading_one_and_two(self):
        actual = get_heading_from_html("<h2>html still rocks-ish!</h2><h1>html rocks-ish!</h1>")
        expected = "html rocks-ish!"
        self.assertEqual(actual, expected)

    def test_no_heading(self):
        actual = get_heading_from_html("<p>html sucks-ish!</p>")
        expected = ""
        self.assertEqual(actual, expected)

    def test_paragraph_in_main(self):
        input_body = """<html><body>
            <p>Outside paragraph.</p>
            <main>
                <p>Main paragraph.</p>
            </main>
        </body></html>"""
        actual = get_paragraph_from_html(input_body)
        expected = "Main paragraph."
        self.assertEqual(actual, expected)

    def test_two_paragraphs_in_main(self):
        input_body = """<html><body>
            <p>Outside paragraph.</p>
            <main>
                <p>Main paragraph 1.</p>
                <p>Main paragraph 2.</p>
            </main>
        </body></html>"""
        actual = get_paragraph_from_html(input_body)
        expected = "Main paragraph 1."
        self.assertEqual(actual, expected)

    def test_no_paragraph_in_main(self):
        input_body = """<html><body>
            <p>Outside paragraph.</p>
            <main>
                <h3>No paragraph to see here!<h3>
            </main>
        </body></html>"""
        actual = get_paragraph_from_html(input_body)
        expected = "Outside paragraph."
        self.assertEqual(actual, expected)

    def test_no_paragraph(self):
        input_body = """<html><body>
            <h1>What are you looking at!?</h2>
            <main>
                <h2>There's nothing to see here!</h2>
            </main>
        </body></html>"""
        actual = get_paragraph_from_html(input_body)
        expected = ""
        self.assertEqual(actual, expected)
