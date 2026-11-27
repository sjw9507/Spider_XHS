from flask import Blueprint

from ..services import user
from .http import request_data, success_response


blueprint = Blueprint("user", __name__, url_prefix="/api/user")


def _user_data():
    return request_data(
        "cookie", "user_url",
        missing="missing required fields: cookie, user_url (user_url must carry xsec_token)",
    )


@blueprint.post("/notes")
def notes():
    data = _user_data()
    return success_response(user.get_user_notes(
        data["user_url"], data["cookie"], data.get("detail", False), data.get("raw", False),
    ))


@blueprint.post("/notes/page")
def notes_page():
    data = _user_data()
    return success_response(user.user_notes_page(
        data["user_url"], data["cookie"], data.get("cursor", ""), data.get("raw", False),
    ))
