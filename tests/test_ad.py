import unittest

from is_even import advertisement


class TestEven(unittest.TestCase):
    def test_ad(self):
        self.assertIsInstance(advertisement(), str)
