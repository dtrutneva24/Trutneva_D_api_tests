def test_get_notes_success(notes_client, created_note_for_get):
    response = notes_client.get_notes()
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


def test_get_notes_without_token(notes_client_without_token):
    response = notes_client_without_token.get_notes()
    assert response.status_code == 401
    assert response.json()["message"] == "Token is missing!"


def test_get_notes_invalid_token(notes_client_invalid_token):
    response = notes_client_invalid_token.get_notes()
    assert response.status_code == 403
    assert "message" in response.json()
