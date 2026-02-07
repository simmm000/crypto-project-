import unittest
from key_manager import generate_keys, get_private_key, get_public_key

class TestKeyManager(unittest.TestCase):

    def test_generate_keys(self):
        private_key, public_key = generate_keys()

        # Check keys are not None
        self.assertIsNotNone(private_key)
        self.assertIsNotNone(public_key)

    def test_get_private_key(self):
        generate_keys()
        private_key = get_private_key()
        self.assertIsNotNone(private_key)

    def test_get_public_key(self):
        generate_keys()
        public_key = get_public_key()
        self.assertIsNotNone(public_key)

if __name__ == "__main__":
    unittest.main()
    