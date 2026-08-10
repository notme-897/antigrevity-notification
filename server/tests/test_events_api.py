import unittest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


class TestEventsAPI(unittest.TestCase):

    def test_root(self):
        response = client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Agent Companion", response.json()["message"])

    def test_auth_token(self):
        response = client.post("/api/v1/auth/token", json={"client_id": "desktop", "secret": "secret"})
        self.assertEqual(response.status_code, 200)
        self.assertIn("access_token", response.json())


if __name__ == "__main__":
    unittest.main()
