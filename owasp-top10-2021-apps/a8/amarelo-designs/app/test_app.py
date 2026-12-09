
import base64
import os
import pickle
import unittest

os.environ.setdefault("FLASK_SECRET_KEY", "test-only-secret-key")
os.environ.setdefault("ADMIN_USERNAME", "admin")
os.environ.setdefault("ADMIN_PASSWORD", "admin")

import app


class SessionTests(unittest.TestCase):
    def setUp(self):
        self.client = app.app.test_client()

    def test_user_route_requires_authenticated_session(self):
        response = self.client.get("/user")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_data(as_text=True), "Não Autorizado!")

    def test_login_creates_signed_session_for_user_route(self):
        response = self.client.post(
            "/admin",
            data={"username": "admin", "password": "admin"},
        )

        self.assertEqual(response.status_code, 302)
        self.assertIn("sessionId=", response.headers["Set-Cookie"])

        response = self.client.get("/user")
        self.assertEqual(response.status_code, 200)

    def test_unsigned_pickle_cookie_cannot_authenticate(self):
        unsigned_cookie = base64.b64encode(
            pickle.dumps({"username": "admin", "admin": True})
        ).decode("ascii")

        response = self.client.get(
            "/user",
            headers={"Cookie": "sessionId=" + unsigned_cookie},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_data(as_text=True), "Não Autorizado!")


if __name__ == "__main__":
    unittest.main()
