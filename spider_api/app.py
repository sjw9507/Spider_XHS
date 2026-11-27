from flask import Flask

from .api import account, comment, note, user
from .api.http import error_response
from .services.common import ApiError


app = Flask(__name__)
app.register_error_handler(ApiError, error_response)
app.register_blueprint(note.blueprint)
app.register_blueprint(user.blueprint)
app.register_blueprint(comment.blueprint)
app.register_blueprint(account.blueprint)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
