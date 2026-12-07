"""
Holds general exception handling here.
"""

class ResponseException(Exception):
    """
    Base inheritance for any future exchange.
    """
    pass

class okxResponseException(ResponseException):
    """
    If there is an error in OKX class (code is not equal to 0 since 0 means it passed), then this serves to raise.

    Parameters
    ----------
    code : str
        The code disseminated from the OKX response.
    msg : str
        The message disseminated by OKX regarding the error.
    """
    def __init__(
            self,
            code: str,
            msg: str
        ) -> None:

        self.code = code
        self.msg = msg
        super().__init__(f"OKX Response Error: Code {self.code} | msg = {self.msg}")
