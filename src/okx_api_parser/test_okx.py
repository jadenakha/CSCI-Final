"""
Demonstrating pytest for A-Level.

https://docs.pytest.org/en/stable/how-to/monkeypatch.html (concerning web apis especially)

Here are a few things we must test, concerning okx.py
- Whether exceptions can be caught reliably with the OKX standard at get_okx() that serves any okxAPI request 
-> OKX always returns a code, msg, and then data.
"""

from typing import Any, Dict, Optional
import pytest
from okx_api_parser.exceptions import okxResponseException
from okx_api_parser.url import BaseURL
from okx_api_parser.okx import okxAPI


def patch_okx_responses(monkeypatch: pytest.MonkeyPatch, msg: Dict[str, Any]) -> None:
    """
    Their example uses requests.get specifically, we hook onto BaseURL and get_request
    """
    def mock_request(
        self: BaseURL, path: str, params: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        return msg

    monkeypatch.setattr(BaseURL, "get_request", mock_request)

def test_okx_all_good_code(monkeypatch: pytest.MonkeyPatch) -> None:
    """
    Tests whether messages pass through fine.
    """
    okx = okxAPI()
    ok_msg: Dict[str, Any] = {"code": "0", "msg": "", "data": [{"instId": "BTC-USDT"}]}
    patch_okx_responses(monkeypatch, ok_msg)

    result = okx.get_okx("/api/v5/public/instruments", params={"instType": "SPOT"})
    assert result == ok_msg

def test_okx_bad_code(monkeypatch: pytest.MonkeyPatch) -> None:
    """
    Tests whether something is raised when code != 0. 
    """
    okx = okxAPI()
    bad_msg: Dict[str, Any] = {"code": "20", "msg": "Example Error 20 Raised", "data": []}
    patch_okx_responses(monkeypatch, bad_msg)

    with pytest.raises(okxResponseException):
        okx.get_okx("/api/v5/public/instruments", params={"instType": "Spot"})
