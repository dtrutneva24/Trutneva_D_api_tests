from utils.data_test import data_for_create_note
from api.notes_api import NotesApi


def test_create_note_201(notes_client):
    title, content = data_for_create_note()
    response = notes_client.create_note(title, content)
    assert response.status_code == 201
    assert response.json()["message"] == "Заметка создана!"


def test_create_note_401(notes_client_without_token):
    title, content = data_for_create_note()
    response = notes_client_without_token.create_note(title, content)
    assert response.status_code == 401
    assert response.json()["message"] == "Token is missing!"


def test_create_note_403():
    client = NotesApi(token="invalid.token.value")
    title, content = data_for_create_note()
    response = client.create_note(title, content)
    assert response.status_code == 403
