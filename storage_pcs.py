"""BaiduPCS-Py client with support for the current share page format."""

from baidupcs_py.baidupcs import BaiduPCSApi
from baidupcs_py.baidupcs.errors import parse_errno
from baidupcs_py.baidupcs.pcs import BaiduPCS, Method

from storage_shares import parse_share_page


class SharePageBaiduPCS(BaiduPCS):
    def shared_paths(self, shared_url):
        if not self._stoken:
            raise ValueError("`STOKEN` is not in `cookies`")

        response = self._request(Method.Get, shared_url, params=None)
        response.raise_for_status()
        self._cookies_update(response.cookies.get_dict())

        data = parse_share_page(response.text)
        errno = data.get("errno")
        if errno is None:
            errno = data.get("error_code")
        if errno is not None:
            error = parse_errno(int(errno))
            if error:
                raise error
        return data


class SharePageBaiduPCSApi(BaiduPCSApi):
    def __init__(self, *, cookies):
        self._baidupcs = SharePageBaiduPCS(cookies=cookies)
