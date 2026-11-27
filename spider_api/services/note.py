from xhs_utils.data_util import handle_note_info

from .common import ApiError, upstream_data, xhs_apis


def get_note_info(note_url, cookie, raw):
    res_json = upstream_data(xhs_apis.get_note_info(note_url, cookie))
    if raw:
        return res_json
    try:
        return format_note(res_json, note_url)
    except Exception as error:
        raise ApiError(str(error)) from error


def format_note(res_json, note_url):
    note_data = res_json["data"]["items"][0]
    note_data["url"] = note_url
    return handle_note_info(note_data)


def search_note(data):
    pos_distance = data.get("pos_distance", 0)
    geo = data.get("geo", "")
    if pos_distance and not geo:
        raise ApiError("geo is required when pos_distance is set")
    res_json = upstream_data(xhs_apis.search_note(
        data["query"], data["cookie"], data.get("page", 1), data.get("sort", 0),
        data.get("note_type", 0), data.get("note_time", 0), data.get("note_range", 0), pos_distance, geo,
    ))
    if data.get("raw", False):
        return res_json
    res_data = res_json.get("data", {})
    notes = [item for item in res_data.get("items", []) if item.get("model_type") == "note"]
    return {"notes": notes, "has_more": res_data.get("has_more", False)}
