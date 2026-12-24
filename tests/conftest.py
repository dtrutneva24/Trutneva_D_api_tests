import os
import pytest
from dotenv import load_dotenv
from api.auth_api import AuthApi
from api.notes_api import NotesApi
from utils.data_test import data_for_create_note

load_dotenv()


@pytest.fixture(scope="session")
def auth_client():
    return AuthApi()


@pytest.fixture(scope="session")
def registered_users(auth_client):
    users = [
        (os.getenv("USER1_EMAIL"), os.getenv("USER1_PASSWORD"), os.getenv("USER1_USERNAME")),
        (os.getenv("USER2_EMAIL"), os.getenv("USER2_PASSWORD"), os.getenv("USER2_USERNAME")),
    ]
    for email, password, username in users:
        if email and password and username:
            resp = auth_client.register(email, password, username)
    return True


@pytest.fixture(scope="session")
def token(auth_client, registered_users):
    return auth_client.get_token()


@pytest.fixture(scope="session")
def token_user2(auth_client, registered_users):
    return auth_client.get_token(
        os.getenv("USER2_EMAIL"),
        os.getenv("USER2_PASSWORD"),
    )


@pytest.fixture
def notes_client(token):
    return NotesApi(token=token)


@pytest.fixture
def notes_client_user2(token_user2):
    return NotesApi(token=token_user2)


@pytest.fixture
def notes_client_without_token():
    return NotesApi()


@pytest.fixture
def notes_client_invalid_token():
    return NotesApi(token="invalid.token.value")


@pytest.fixture
def created_note_for_delete(notes_client):
    title, content = data_for_create_note()
    notes_client.create_note(title, content)
    notes = notes_client.get_notes().json()
    note_id = next(n["id"] for n in notes if n["title"] == title)
    return {"id": note_id, "title": title}


@pytest.fixture
def created_note_for_get(notes_client):
    title, content = data_for_create_note()
    notes_client.create_note(title, content)
    notes = notes_client.get_notes().json()
    note_id = next(n["id"] for n in notes if n["title"] == title)
    yield {"id": note_id, "title": title}
    notes_client.delete_note(note_id)


@pytest.fixture
def created_note_for_post(notes_client):
    created = []
    yield created
    for note_id in created:
        notes_client.delete_note(note_id)
