from flask import Blueprint

from ..services import note
from .http import request_data, success_response


blueprint = Blueprint("note", __name__, url_prefix="/api/note")


@blueprint.post("/info")
def info():
    data = request_data(
        "cookie", "note_url",
        missing="missing required fields: cookie, note_url (note_url must carry xsec_token)",
    )
    return success_response(note.get_note_info(data["note_url"], data["cookie"], data.get("raw", False)))


@blueprint.post("/search")
def search():
    return success_response(note.search_note(request_data("cookie", "query")))
