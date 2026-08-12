import unittest, crawl

class TestNormalizeURL(unittest.TestCase):
    def test_secure(self):
        self.assertEqual(crawl.normalize_url("https://www.boot.dev/blog/path/"), "www.boot.dev/blog/path")
        self.assertEqual(crawl.normalize_url("https://www.boot.dev/blog/path/"), "www.boot.dev/blog/path")

    def test_unsecure(self):
        self.assertEqual(crawl.normalize_url("http://www.boot.dev/blog/path/"), "www.boot.dev/blog/path")
        self.assertEqual(crawl.normalize_url("http://www.boot.dev/blog/path/"), "www.boot.dev/blog/path")

    def test_noprotocol(self):
        self.assertEqual(crawl.normalize_url("www.boot.dev/blog/path"), "www.boot.dev/blog/path")
