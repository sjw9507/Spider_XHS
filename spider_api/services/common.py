from apis.xhs_pc_apis import XHS_Apis


xhs_apis = XHS_Apis()


class ApiError(ValueError):
    pass


def upstream_data(result):
    success, message, data = result
    if not success:
        raise ApiError(message)
    return data
