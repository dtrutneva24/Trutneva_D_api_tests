from utils.data_test import data_for_create_note


def test_create_note_success(notes_client, created_note_for_post):
    """Успешное создание заметки — 201"""
    title, content = data_for_create_note()
    response = notes_client.create_note(title, content)
    assert response.status_code == 201
    assert response.json()["message"] == "Заметка создана!"

    notes = notes_client.get_notes().json()
    note_id = next(n["id"] for n in notes if n["title"] == title)
    created_note_for_post.append(note_id)


def test_create_note_without_token(notes_client_without_token):
    """Без токена — 401"""
    title, content = data_for_create_note()
    response = notes_client_without_token.create_note(title, content)
    assert response.status_code == 401
    assert response.json()["message"] == "Token is missing!"


def test_create_note_invalid_token(notes_client_invalid_token):
    """Неверный токен — 403"""
    title, content = data_for_create_note()
    response = notes_client_invalid_token.create_note(title, content)
    assert response.status_code == 403
    assert "message" in response.json()
