from api.base_api import BaseApi


class NotesApi(BaseApi):
    ENDPOINT = "/api/notes"

    def __init__(self, token=None):
        self.token = token

    def _headers(self):
        headers = super()._headers()
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        return headers

    def create_note(self, title, content):
        return self.post(self.ENDPOINT, json={"title": title, "content": content})

    def get_notes(self):
        return self.get(self.ENDPOINT)

    def delete_note(self, note_id):
        return self.delete(self.ENDPOINT, note_id)
