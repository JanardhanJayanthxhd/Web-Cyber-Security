import base64
import json


def test_unsigned_jwt_is_rejected(client):
    header = base64.urlsafe_b64encode(b'{"alg":"none","typ":"JWT"}').rstrip(b"=").decode()
    body = base64.urlsafe_b64encode(b'{"sub":"1","exp":4102444800}').rstrip(b"=").decode()
    token = f"{header}.{body}."

    response = client.get("/auth/jwt/me", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 401
