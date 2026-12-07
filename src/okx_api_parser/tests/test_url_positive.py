"""
Demonstrating pytest for A-Level work, for positive responses.
A positive response is defined as those that go through the general accepted workflow.

Jaden Akhaphong

https://docs.pytest.org/en/stable/how-to/monkeypatch.html (concerning web apis especially)
"""

from typing import Any
import pytest
import requests
from okx_api_parser.url import BaseURL

class PositiveMockResponse:
    """
    Fully hijacks standard static methods to produce a positive response.
    """
    @staticmethod 
    def json() -> dict[str, Any]:
        """Completely hijacks requests.json()"""
        return {"test": 1}

    @staticmethod 
    def raise_for_status() -> None:
        """Hijacks raise_for_status() so that it always passes."""
        pass

def test_baseurl_init_strip() -> None:
    """Makes sure that the end of a sensible link stays clear."""
    baseurl_init = BaseURL("https://my.okx.com/", 15)
    assert baseurl_init.url == "https://my.okx.com"

def test_baseurl_json_return(monkeypatch: pytest.MonkeyPatch) -> None:
    """Makes sure that data is actually returned."""
    baseurl_init = BaseURL("https://my.okx.com/", 15)
    def mock_get(*args: Any, **kwargs: Any):
            """General hijack for requests.get() where anything returns this"""
            return PositiveMockResponse()

    monkeypatch.setattr(requests, "get", mock_get)

    assert baseurl_init.get_request("/api/v5/public/instruments") == {"test": 1}

def test_baseurl_conjoin(monkeypatch: pytest.MonkeyPatch) -> None:
    """Makes sure that URLs can conjoin fine."""
    baseurl_init = BaseURL("https://my.okx.com/", 15)
    conjoined: list[str] = []

    def mock_get(url: str, params=None, timeout=None):
        """Satisfies the requests.get() that happens in baseurl, 
        but inputs not needed because responses are hijacked anyways."""
        conjoined.append(url)
        return PositiveMockResponse()

    monkeypatch.setattr(requests, "get", mock_get)

    baseurl_init.get_request("/api/v5/public/instruments")
    assert conjoined[0] == "https://my.okx.com/api/v5/public/instruments"
