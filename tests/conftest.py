import pytest
from api.auth_api import AuthApi
from api.notes_api import NotesApi


@pytest.fixture(scope="session")
def token():
    return AuthApi().get_token()


@pytest.fixture
def notes_client(token):
    return NotesApi(token=token)


@pytest.fixture
def notes_client_without_token():
    return NotesApi()


@pytest.fixture
def teardown_notes(notes_client):
    ids = []
    yield ids
    for note_id in ids:
        notes_client.delete_note(note_id)
