"""
error
This module defines error class
:copyright: (c) 2022 by Timeplus
:license: Apache2, see LICENSE for more details.
"""

from sqlalchemy.exc import CompileError
from swagger_client.rest import ApiException


class TimeplusAPIError(Exception):
    """Exception raised for errors in the timeplus api.
    Attributes:
        message -- explanation of the error
    """

    def __init__(self, message="failed to call timeplus API"):
        self.message = message
        super().__init__(self.message)


class EndpointNotFoundError(ApiException):
    """The server has no route for this API call.

    Not every Timeplus deployment serves every REST endpoint. This is raised
    instead of a bare 404 so the caller can tell "this server does not support
    the feature" from "the resource does not exist".
    """

    def __init__(self, action, cause):
        super().__init__(
            status=cause.status,
            reason=f"{action} is not supported by this Timeplus server "
            "(the server has no such REST endpoint)",
        )
        self.body = cause.body
        self.headers = cause.headers

    def __str__(self):
        return f"({self.status})\nReason: {self.reason}\n"


def raise_if_endpoint_missing(error, action):
    """Raise EndpointNotFoundError if `error` is the server router's 404.

    The router answers an unknown route with the plain text
    "404 page not found"; a 404 from the API itself carries a JSON body.
    """
    body = error.body or b""
    if isinstance(body, str):
        body = body.encode()
    if error.status == 404 and body.strip() == b"404 page not found":
        raise EndpointNotFoundError(action, error) from error


class Error(Exception):
    pass


class Warning(Exception):
    pass


class InterfaceError(Error):
    pass


class DatabaseError(Error):
    pass


class InternalError(DatabaseError):
    pass


class OperationalError(DatabaseError):
    pass


class ProgrammingError(DatabaseError):
    pass


class IntegrityError(DatabaseError):
    pass


class DataError(DatabaseError):
    pass


class NotSupportedError(CompileError):
    pass
