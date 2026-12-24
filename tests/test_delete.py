from utils.data_test import data_for_create_note


def test_delete_note_success(notes_client, created_note_for_delete):
    response = notes_client.delete_note(created_note_for_delete["id"])
    assert response.status_code == 200


def test_delete_note_not_found(notes_client):
    response = notes_client.delete_note(999_999_999)
    assert response.status_code == 404


def test_delete_note_without_token(notes_client_without_token):
    response = notes_client_without_token.delete_note(1)
    assert response.status_code == 401
    assert response.json()["message"] == "Token is missing!"


def test_delete_note_invalid_token(notes_client_invalid_token):
    response = notes_client_invalid_token.delete_note(1)
    assert response.status_code == 403


def test_delete_note_other_user(notes_client, notes_client_user2):
    title, content = data_for_create_note()
    notes_client.create_note(title, content)
    notes = notes_client.get_notes().json()
    note_id = next(n["id"] for n in notes if n["title"] == title)

    response = notes_client_user2.delete_note(note_id)
    assert response.status_code in (403, 409)

    get_resp = notes_client.get_notes()
    assert any(n["id"] == note_id for n in get_resp.json())

    notes_client.delete_note(note_id)
