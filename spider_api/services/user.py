from urllib.parse import parse_qsl, urlparse

from loguru import logger

from .common import ApiError, upstream_data, xhs_apis
from .note import format_note


def get_user_notes(user_url, cookie, detail, raw):
    notes = upstream_data(xhs_apis.get_user_all_notes(user_url, cookie))
    if not detail:
        return notes

    detailed_notes = []
    for note in notes:
        note_url = f"https://www.xiaohongshu.com/explore/{note['note_id']}?xsec_token={note['xsec_token']}"
        success, _, res_json = xhs_apis.get_note_info(note_url, cookie)
        if success:
            try:
                detailed_notes.append(res_json if raw else format_note(res_json, note_url))
            except Exception as error:
                logger.warning("获取笔记详情失败 ({})", type(error).__name__)
    return detailed_notes


def user_notes_page(user_url, cookie, cursor, raw):
    try:
        url = urlparse(user_url)
        user_id = url.path.split("/")[-1]
        query = dict(parse_qsl(url.query))
        xsec_token = query.get("xsec_token", "")
        xsec_source = query.get("xsec_source", "pc_search")
    except Exception as error:
        raise ApiError(f"invalid user_url: {error}") from error
    res_json = upstream_data(xhs_apis.get_user_note_info(user_id, cursor, cookie, xsec_token, xsec_source))
    if raw:
        return res_json
    res_data = res_json.get("data", {})
    return {
        "notes": res_data.get("notes", []),
        "has_more": res_data.get("has_more", False),
        "cursor": str(res_data.get("cursor", "")),
    }
