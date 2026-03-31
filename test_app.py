import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_dashboard_loads(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b"Nifty Watchlist" in response.data
