import os
import requests

BASE_URL = os.environ.get("BASE_URL", "http://nginx")

def test_get_returns_200():
        response = requests.get(BASE_URL + '/')
        assert response.status_code == 200

def test_post_entry():
    response = requests.post(
    BASE_URL + "/",
    data={"name": "Test", "message": "Runtime test"}
    )
    assert response.status_code in [200, 302]


def test_health():
    response = requests.get(BASE_URL + '/health')
    assert response.status_code == 200

def test_delete_entry():
    import re

    post_response = requests.post(
        BASE_URL + "/",
        data={"name": "Delete test", "message": "To be deleted"},
        allow_redirects=True
    )
    assert post_response.status_code == 200

    get_response = requests.get(BASE_URL + "/")
    assert get_response.status_code == 200

    match = re.search(r'deleteEntry\((\d+)\)', get_response.text)
    assert match, "Ingen entries fundet at slette"
    entry_id = match.group(1)

    delete_response = requests.delete(BASE_URL + f"/entry/{entry_id}")
    assert delete_response.status_code == 204
