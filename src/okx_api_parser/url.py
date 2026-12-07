"""
Serves as the base for turning and converting JSON APIs to readable data.
Jaden Akhaphong

Raises
------
exc
    _description_
"""
from typing import Any, Optional
from okx_api_parser.exceptions import ResponseException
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

    def get_request(self, path: str, params: Optional[dict[str, Any]] = None) -> dict[str, Any] | list[Any]:
        """
        Composable way to query into a respective form. 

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
        if path[0] == "/": # Prevents "//"
            path = path[1:]

        conjoined_url: str = f"{self.url}/{path}"
        try:
            reqw: requests.Response = requests.get(
                conjoined_url, 
                params, 
                timeout = self.timeout
            )
            reqw.raise_for_status() # Only raises if an HTTP Error occurs, see https://www.geeksforgeeks.org/python/response-raise_for_status-python-requests/

            return reqw.json()

        except requests.exceptions.HTTPError as httperr:
            raise ResponseException(f"HTTP Error Occured: {httperr}") from httperr
        except requests.exceptions.RequestException as exc:
            raise ResponseException(f"Request Failed! : {exc}") from exc
