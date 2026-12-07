"""
Demonstrating pytest with OKX.

Understand the functions of OKX:
- Inherits from BaseURL with its own exception handling on valid links.
- Creates a get_okx(
            self, 
            path: str, 
            params: Optional[Dict[str, Any]] = None
        ) -> Dict[str, Any]:

function that is a wrapper of get_request() from BaseURL. The extra thing that this adds
is a check for the code. OKX will always report a code, message, and data. If the code
is not zero, then there is an issue. This is what needs to be tested. Meaning we have 
pretty much most things covered in composition for errors. Edge cases probably still exist,
but generally:

- If the request itself has an error, (HTTP, timeout, or other), BaseURL handles that.
- If the request goes through, but there is an error with the request for it being malformed
or missing an argument, the exchange returns a code that we handle.

Best of all worlds!

https://docs.pytest.org/en/stable/how-to/monkeypatch.html (concerning web apis especially)
"""

from typing import Any
import pytest
from okx_api_parser.exceptions import okxResponseException
from okx_api_parser.okx import okxAPI, BaseURL

def test_get_okx_good_msg(monkeypatch: pytest.MonkeyPatch) -> None:
    """A good message is defined as one where the code IS zero."""
    okx_init = okxAPI()
    def positive_mock_response(*args: Any, **kwargs: Any) -> dict[str, Any]:
        """To always return this data."""
        return {"code": "0", "msg": "", "data": [{"instId": "BTC-USDT"}]}

    monkeypatch.setattr(BaseURL, "get_request", positive_mock_response)

    assert okx_init.get_okx("/api/v5/public/instruments") == {"code": "0", "msg": "", "data": [{"instId": "BTC-USDT"}]}

def test_get_okx_bad_msg(monkeypatch: pytest.MonkeyPatch) -> None:
    """A bad message is defined as one where the code IS NOT zero."""
    okx_init = okxAPI()
    def negative_mock_response(*args: Any, **kwargs: Any) -> dict[str, Any]:
        """To always return this data."""
        return {"code": "1", "msg": "Testing Error!", "data": [{"instId": "BTC-USDT"}]}

    monkeypatch.setattr(BaseURL, "get_request", negative_mock_response)
    with pytest.raises(okxResponseException):
        okx_init.get_okx("/api/v5/public/instruments")

