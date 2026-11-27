from flask import jsonify, request

from ..services.common import ApiError


def request_data(*fields, missing=None):
    data = request.get_json()
    if not isinstance(data, dict) or any(field not in data for field in fields):
        raise ApiError(missing or f"missing required fields: {', '.join(fields)}")
    return data


def success_response(data):
    return jsonify(code=0, msg="success", data=data)


def error_response(error):
    return jsonify(code=-1, msg=str(error), data=None)
