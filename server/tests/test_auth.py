import unittest
from app.auth import create_access_token


class TestServerAuth(unittest.TestCase):

    def test_token_creation(self):
        token = create_access_token({"sub": "test_client"})
        self.assertIsNotNone(token)
        self.assertIsInstance(token, str)


if __name__ == "__main__":
    unittest.main()
