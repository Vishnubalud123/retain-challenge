import pytest
from app.main import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_shorten_valid_url(client):
    response = client.post('/api/shorten', json={"url": "https://example.com"})
    assert response.status_code == 201
    assert "short_code" in response.get_json()

def test_shorten_invalid_url(client):
    response = client.post('/api/shorten', json={"url": "invalid"})
    assert response.status_code == 400

def test_redirect_and_stats(client):
    response = client.post('/api/shorten', json={"url": "https://example.com"})
    data = response.get_json()
    short_code = data["short_code"]

    redirect_res = client.get(f'/{short_code}')
    assert redirect_res.status_code == 302

    stats_res = client.get(f'/api/stats/{short_code}')
    stats = stats_res.get_json()
    assert stats["url"] == "https://example.com"
    assert stats["clicks"] >= 1

def test_nonexistent_redirect(client):
    res = client.get('/abcdef')
    assert res.status_code == 404

def test_nonexistent_stats(client):
    res = client.get('/api/stats/abcdef')
    assert res.status_code == 404