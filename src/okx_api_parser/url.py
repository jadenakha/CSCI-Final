"""
Serves as the base for turning and converting JSON APIs to readable data.
Jaden Akhaphong

Raises
------
exc
    _description_
"""
from typing import Dict, Any, Optional, List
import requests # https://requests.readthedocs.io/en/latest/api/#

class BaseURL:
    """
    Serves as the base class / template to create and query any URL to JSON.

    Parameters
    ----------
    url : str
        The URL to your exchange.
    timeout : float, optional
        How long until your response times out, by default 15.0
    """
    def __init__(self, url: str, timeout: float = 15.0) -> None:
        if url[-1] == "/": # Ensures that "https://www.okx.com/" is "https://www.okx.com"
            url = url[:-1]

        self.url = url
        self.timeout = timeout

    def get_request(self, path: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any] | List[Any]:
        """
        Composable way to query into a respective form. We do not handle errors as the request library has its own handling, and other edge cases (defined by exchange return messages) can be handled in the composable class.

        Parameters
        ----------
        path : str
            The path after your base URL. For example, base is okx.com, and you would like to read from /api/v5/public/instruments... you'd put it here.
        params : Optional[Dict[str, Any]], optional
            Allows you to input parameters for any link as required from documentation, by default None

        Returns
        -------
        Dict[str, Any] | List[Any]
            Expected return format of most REST APIs for us
        """
        conjoined_url: str = f"{self.url}/{path}"

        reqw: requests.Response = requests.get(conjoined_url, params, timeout = self.timeout)
        return reqw.json()


