from okx_api_parser.exceptions import okxResponseException
from okx_api_parser.url import BaseURL
from typing import Any, Optional


class okxAPI(BaseURL):
    """
    Derived from https://my.okx.com/docs-v5/en/?language=shell#public-data-rest-api-get-instruments, 
    this serves as an example for composability offered by classes above.

    Parameters
    ----------
    BaseURL : BaseURL
        Inherited base class for requesting data.

    Returns
    -------
    dict[str, Any]
        The response format of OKX.

    Raises
    ------
    okxResponseException
        If the request has a code not 0, an exception is raised stating the code and message.
    """
    def __init__(
            self, 
            url: str = "https://my.okx.com", 
            timeout: float = 15
        ) -> None:

        super().__init__(url, timeout)

    def get_okx(
            self, 
            path: str, 
            params: Optional[dict[str, Any]] = None
        ) -> dict[str, Any]:
        """
        Wraps the get_request from inherited class BaseURL with api specific error handling.

        Parameters
        ----------
        path : str
            The path after your base URL. For example, base is okx.com, and you would like to read from /api/v5/public/instruments... you'd put it here.
        params : Optional[dict[str, Any]], optional
            Allows you to input parameters for any link as required from documentation, by default None

        Returns
        -------
        dict[str, Any]
            Expected return format of relevant OKX apis

        Raises
        ------
        okxResponseException
            If the request has a code not 0, an exception is raised stating the code and message.
        """
        okx_request = self.get_request(
            path, 
            params=params
        )

        if okx_request["code"] != "0": # type: ignore because OKX will always return these
            raise okxResponseException(
                okx_request["code"], # type: ignore
                okx_request["msg"] # type: ignore
            )

        return okx_request # type: ignore

    def validate_ticker(
            self, 
            inst_type: str, 
            inst_id: Optional[str] = None
        ) -> dict[str, Any]:
        """
        Validates if a ticker exists.

        Parameters
        ----------
        inst_type : str
            Using https://my.okx.com/docs-v5/en/?language=shell#public-data-rest-api-get-instruments, inst_type is required for example SPOT or OPTIONS...
        inst_id : Optional[str], optional
            Instrument ID for a specific query, for example ticker BTC-USDT, by default None

        Returns
        -------
        dict[str, Any]
            Expected format for requests.
        """

        req = self.get_okx(
            "/api/v5/public/instruments", 
            params={"instType": inst_type, "instId": inst_id}
        )
        return req

if __name__ == "__main__":
    test = okxAPI()
    print(test.validate_ticker("SPOT", "BTC-USDT"))
