"""
Demonstrating pytest for A-Level.

https://docs.pytest.org/en/stable/how-to/monkeypatch.html (concerning web apis especially)

Here are a few things we must test, concerning url.py
- Whether BaseURL handles things like timeouts on its own.
"""
from typing import Any
import pytest
import requests
from okx_api_parser.url import BaseURL

def test_patch_okx_responses(monkeypatch: pytest.MonkeyPatch) -> None:
    """
    Hook onto the attribute to return a mock request.
    """

    baseurl_init = BaseURL("https://my.okx.com", 15)
    def mock_get(*args: Any, **kwargs: Any): # requests.get takes *agrs and **kwargs, https://docs.pytest.org/en/stable/how-to/monkeypatch.html#monkeypatching-returned-objects-building-mock-classes
        raise requests.exceptions.Timeout()

    monkeypatch.setattr(BaseURL, "get_request", mock_get)

    with pytest.raises(requests.exceptions.Timeout):
        baseurl_init.get_request("/api/v5/public/instruments", params={"instType": "SPOT"})
