import unittest
from unittest.mock import patch
from processor import process_once
from spiders import app, ebay, offline_http


class OfflineTests(unittest.TestCase):

    @patch("socket.socket.connect", side_effect=AssertionError("Network disabled"))
    def test_product_extraction(self, blocked):
        amazon, ebay_title, elapsed = process_once()
        self.assertEqual(amazon, "Demo Wireless Headphones")
        self.assertEqual(ebay_title, "Demo Wireless Keyboard")
        self.assertGreaterEqual(elapsed, 0)
        blocked.assert_not_called()

    def test_repeated_execution(self):
        process_once()
        process_once()
        self.assertEqual(len(app.A_product), 1)
        self.assertEqual(len(ebay.ebay_product), 1)

    def test_unknown_url_rejected(self):
        with self.assertRaises(ValueError):
            offline_http.get("https://example.invalid/")


if __name__ == "__main__":
    unittest.main()
