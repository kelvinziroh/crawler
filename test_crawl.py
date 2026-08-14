import unittest
from crawl import *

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

    def test_urls(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><a href="https://crawler-test.com"><span>Boot.dev</span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com"]
        self.assertEqual(actual, expected)

    def test_multiple_urls(self):
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <a href="https://crawler-test.com">
                <span>Boot.dev</span>
            </a>
            <a href="https://crawler-test2.com">
                <span>Boot.dev</span>
            </a>
            <a href="https://crawler-test3.com">
                <span>Boot.dev</span>
            </a>
        </body></html>"""
        actual = get_urls_from_html(input_body, input_url)
        expected = [
            "https://crawler-test.com",
            "https://crawler-test2.com",
            "https://crawler-test3.com"
        ]
        self.assertEqual(actual, expected)

    def test_relative_urls(self):
        input_url = "https//crawler-test.com"
        input_body = """<html><body>
            <a href="/about-us">
                <span>About Us</span>
            </a>
            <a href="/about-us/founders">
                <span>Our Founders</span>
            </a>
            <a href="/about-us/founders/lavinci">
                <span>Lavinci</span>
            </a>
        </body></html>"""
        actual = get_urls_from_html(input_body, input_url)
        expected = [
            "https://crawler-test.com/about-us",
            "https://crawler-test.com/about-us/founders",
            "https://crawler-test.com/about-us/founders/lavinci"
        ]

    def test_no_urls(self):
        input_url = "https//crawler-test.com"
        input_body = "<p>No more clickable links here!</p>"
        actual = get_urls_from_html(input_body, input_url)
        expected = []
        self.assertEqual(actual, expected)

    def test_get_images_from_html_relative(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><img src="/logo.png" alt="Logo"></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/logo.png"]
        self.assertEqual(actual, expected)

    def test_get_images_from_html_absolute(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><img src="https://crawler-test.com/logo.png" alt="Logo"></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/logo.png"]
        self.assertEqual(actual, expected)

    def test_extract_page_data_basic(self):
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <h1>Test Title</h1>
            <p>This is the first paragraph.</p>
            <a href="/link1">Link 1</a>
            <img src="/image1.jpg" alt="Image 1">
        </body></html>"""
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://crawler-test.com",
            "heading": "Test Title",
            "first_paragraph": "This is the first paragraph.",
            "outgoing_links": ["https://crawler-test.com/link1"],
            "image_urls": ["https://crawler-test.com/image1.jpg"]
        }
