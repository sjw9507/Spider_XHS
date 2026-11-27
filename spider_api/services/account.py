import requests

from xhs_utils.xhs_util import generate_request_params

from .common import ApiError, xhs_apis


def check_login(cookie):
    if not isinstance(cookie, str) or "=" not in cookie or "\r" in cookie or "\n" in cookie:
        raise ApiError("cookie 格式错误")
    try:
        path = "/api/sns/web/v2/user/me"
        headers, cookies, _ = generate_request_params(cookie.strip(), path, "", "GET")
        response = requests.get(
            xhs_apis.base_url + path, headers=headers, cookies=cookies, timeout=(3, 8),
            allow_redirects=False,
        )
        if response.status_code == 401:
            return False
        response.raise_for_status()
        if response.status_code != 200:
            raise ApiError("小红书未返回登录状态")
        result = response.json()
    except Exception as error:
        raise ApiError("小红书登录状态查询失败") from error

    if isinstance(result, dict):
        message = result.get("msg")
        if result.get("success") is False and message in ("未登录", "请先登录", "登录已过期", "登录已失效"):
            return False
        data = result.get("data")
        if result.get("success") is True and isinstance(data, dict):
            if data.get("guest") is True:
                return False
            if data.get("guest") in (None, False) and data.get("user_id"):
                return True
    raise ApiError("小红书未返回可确认的登录状态")
