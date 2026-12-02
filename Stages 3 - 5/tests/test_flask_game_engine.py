import pytest
import sys, os

# Add parent folder to Python path so we can import flask_game_engine.py
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from flask_game_engine import orthello_app as app

@pytest.fixture
def client():
    app.testing = True
    return app.test_client()

def test_index_route(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Reversi" in response.data

def test_reset_game(client):
    response = client.get("/reset_game")
    assert response.status_code == 200

def test_save_and_load_game(client):
    client.get("/reset_game")
    save_response = client.get("/save_game")
    assert save_response.status_code == 200

    load_response = client.get("/load_game")
    assert load_response.status_code == 200
