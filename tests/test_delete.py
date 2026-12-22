from utils.data_test import data_for_create_note


def test_delete_note_200(notes_client):
    title, content = data_for_create_note()
    notes_client.create_note(title, content)

    notes = notes_client.get_notes().json()
    note_id = notes[-1]["id"]

    response = notes_client.delete_note(note_id)
    assert response.status_code == 200


def test_delete_note_404(notes_client):
    response = notes_client.delete_note(999_999_999)
    assert response.status_code == 404


def test_delete_note_401(notes_client_without_token):
    response = notes_client_without_token.delete_note(1)
    assert response.status_code == 401
