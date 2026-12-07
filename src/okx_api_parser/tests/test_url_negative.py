"""
Demonstrating pytest and negative reactions.
Negative reactions are defined as those that interrupt the workflow (raises, exceptions)

Jaden Akhaphong

https://docs.pytest.org/en/stable/how-to/monkeypatch.html (concerning web apis especially)
"""

from typing import Any
from okx_api_parser.exceptions import ResponseException
import pytest
import requests
from okx_api_parser.url import BaseURL

def test_base_timeout(monkeypatch: pytest.MonkeyPatch) -> None:
    """
    Tests base url if it catches timeouts.
    """

    baseurl_init = BaseURL("https://my.okx.com", 15)
    def mock_get(*args: Any, **kwargs: Any): # requests.get takes *agrs and **kwargs, https://docs.pytest.org/en/stable/how-to/monkeypatch.html#monkeypatching-returned-objects-building-mock-classes
        raise requests.exceptions.Timeout

    monkeypatch.setattr(requests, "get", mock_get)

    with pytest.raises(ResponseException):
        baseurl_init.get_request("/api/v5/public/instruments")

def test_baseurl_http_error(monkeypatch: pytest.MonkeyPatch) -> None:
    """
    Tests HTTP Error Handling
    """

    baseurl_init = BaseURL("okx.com", 15)
    def mock_get(*args: Any, **kwargs: Any): # requests.get takes *agrs and **kwargs, https://docs.pytest.org/en/stable/how-to/monkeypatch.html#monkeypatching-returned-objects-building-mock-classes
        """Every requests.get() raises an HTTP Error"""
        raise requests.exceptions.HTTPError

    monkeypatch.setattr(requests, "get", mock_get) 

    with pytest.raises(ResponseException):
        baseurl_init.get_request("/api/v5/public/instruments")

if __name__ == '__main__':
    # https://docs.pytest.org/en/stable/how-to/usage.html#calling-pytest-through-python-m-pytest
    # and google but its the same concept as `pytest [directory] [arg]`
    pytest.main([__file__, "-s"])
