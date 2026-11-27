from xhs_utils.data_util import handle_comment_info

from .common import upstream_data, xhs_apis


def _format_comment(comment, note_url):
    comment["note_url"] = note_url
    return handle_comment_info(comment)


def comments_page(note_id, xsec_token, cookie, cursor, raw):
    res_json = upstream_data(xhs_apis.get_note_out_comment(note_id, cursor, xsec_token, cookie))
    if raw:
        return res_json
    note_url = f"https://www.xiaohongshu.com/explore/{note_id}?xsec_token={xsec_token}"
    res_data = res_json.get("data", {})
    return {
        "comments": [_format_comment(comment, note_url) for comment in res_data.get("comments", [])],
        "has_more": res_data.get("has_more", False),
        "cursor": res_data.get("cursor", ""),
    }


def top_comments(note_id, xsec_token, cookie, raw):
    comments = upstream_data(xhs_apis.get_note_all_out_comment(note_id, xsec_token, cookie))
    if raw:
        return comments
    note_url = f"https://www.xiaohongshu.com/explore/{note_id}?xsec_token={xsec_token}"
    return [_format_comment(comment, note_url) for comment in comments]


def all_comments(note_url, cookie, raw):
    comments = upstream_data(xhs_apis.get_note_all_comment(note_url, cookie))
    if raw:
        return comments
    result = []
    for comment in comments:
        comment_info = _format_comment(comment, note_url)
        comment_info["sub_comments"] = [
            _format_comment(sub, note_url) for sub in comment.get("sub_comments", [])
        ]
        result.append(comment_info)
    return result
