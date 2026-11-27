from flask import Blueprint

from ..services import comment
from .http import request_data, success_response


blueprint = Blueprint("comment", __name__, url_prefix="/api/note/comments")


@blueprint.post("/page")
def page():
    data = request_data("cookie", "note_id", "xsec_token")
    return success_response(comment.comments_page(
        data["note_id"], data["xsec_token"], data["cookie"], data.get("cursor", ""), data.get("raw", False),
    ))


@blueprint.post("/top")
def top():
    data = request_data("cookie", "note_id", "xsec_token")
    return success_response(comment.top_comments(
        data["note_id"], data["xsec_token"], data["cookie"], data.get("raw", False),
    ))


@blueprint.post("/all")
def all_comments():
    data = request_data(
        "cookie", "note_url",
        missing="missing required fields: cookie, note_url (note_url must carry xsec_token)",
    )
    return success_response(comment.all_comments(data["note_url"], data["cookie"], data.get("raw", False)))
