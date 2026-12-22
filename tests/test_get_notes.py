from api.notes_api import NotesApi


def test_get_notes_200(notes_client):
    response = notes_client.get_notes()
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_notes_401(notes_client_without_token):
    response = notes_client_without_token.get_notes()
    assert response.status_code == 401
    assert response.json()["message"] == "Token is missing!"


def test_get_notes_403():
    client = NotesApi(token="invalid.token.value")
    response = client.get_notes()
    assert response.status_code == 403
