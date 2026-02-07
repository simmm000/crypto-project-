import unittest
from key_manager import generate_keys
from crypto_utils import sign_data, verify_signature

class TestCryptoUtils(unittest.TestCase):

    def setUp(self):
        # Generate fresh keys before each test
        self.private_key, self.public_key = generate_keys()
        self.data = b"Test message for digital signature"

    def test_sign_data(self):
        signature = sign_data(self.private_key, self.data)
        self.assertIsNotNone(signature)
        self.assertIsInstance(signature, bytes)

    def test_verify_valid_signature(self):
        signature = sign_data(self.private_key, self.data)
        result = verify_signature(self.public_key, self.data, signature)
        self.assertTrue(result)

    def test_verify_invalid_signature(self):
        signature = sign_data(self.private_key, self.data)
        tampered_data = b"Tampered message"

        result = verify_signature(self.public_key, tampered_data, signature)
        self.assertFalse(result)

    def test_verify_wrong_key(self):
        signature = sign_data(self.private_key, self.data)

        # Generate another key pair
        _, wrong_public_key = generate_keys()

        result = verify_signature(wrong_public_key, self.data, signature)
        self.assertFalse(result)

if __name__ == "__main__":
    unittest.main()
    