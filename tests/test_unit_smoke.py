import pytest
from app.app import app as flask_app

@pytest.fixture
def client():
    flask_app.config['TESTING'] = True
    with flask_app.test_client() as client:
        yield client

def test_post_missing_name_returns_400(client):
    response = client.post('/', data={'name': '', 'message': ''})
    assert response.status_code == 400

def test_delete_on_root_returns_405(client):
    response = client.delete('/')
    assert response.status_code == 405

def test_put_on_root_returns_405(client):
    response = client.put('/')
    assert response.status_code == 405
