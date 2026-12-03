import datetime
import decimal
import os
import json
import re
import itertools
from collections import namedtuple

from swagger_client.rest import ApiException

from timeplus import Environment, Query, Stream, View, ExternalStream
from timeplus.error import DatabaseError, Error, ProgrammingError


def check_closed(f):
    """Decorator that checks if connection/cursor is closed.

    Parameters:
    f: Function - Function to wrap around.

    Returns:
    Function: Wrapped function.
    """

    def wrap(self, *args, **kwargs):
        """Wrapper function to check if a connection or cursor is closed.
        Throws an error if it is closed.
        """
        if self.closed:
            raise Error("{klass} already closed".format(klass=self.__class__.__name__))
        return f(self, *args, **kwargs)

    return wrap


def check_result(f):
    """
    Decorator that checks if the cursor has results from `execute`.

    Parameters:
    f: Function - Function to wrap around.

    Returns:
    Function: Wrapped function.
    """

    def wrap(self, *args, **kwargs):
        """
        Wrapper function to check if the cursor has results from `execute`.
        Throws an error if no results are found.
        """
        if self._results is None:
            raise Error("Called before `execute`")
        return f(self, *args, **kwargs)

    return wrap


def connect(
    host="localhost",
    port=443,
    scheme="https",
    path="",
    user=None,
    password=None,
    context=None,
    header=False,
    ssl_verify_cert=True,
    ssl_client_cert=None,
    proxies=None,
):
    """
    Function to establish a connection with a server.

    Parameters:
    host: String - Server address. Default is "localhost".
    port: Integer - Port to connect to. Default is 443.
    scheme: String - Connection scheme. Default is "https".
    path: String - Server path. Default is "".
    user: String - Username for the connection. Default is None.
    password: String - Password for the connection. Default is None.
    context: String - Context for the connection. Default is None.
    header: Boolean - Whether to include header in the connection request. Default is False.
    ssl_verify_cert: Boolean - Whether to verify SSL certificate. Default is True.
    ssl_client_cert: String - SSL client certificate. Default is None.
    proxies: Dictionary - Dictionary of proxy servers. Default is None.

    Returns:
    Connection: A Connection object.
    """
    address = f"{scheme}://{host}:{port}"
    workspace = path
    if user is not None and password is not None:
        return Connection(address, None, workspace, user, password)
    else:
        apikey = password
        return Connection(address, apikey, workspace, None, None)


class Connection(object):
    """Connection to a Timeplus workspace."""

    def __init__(
        self,
        address="http://localhost:8000",
        apikey=None,
        workspace=None,
        username=None,
        password=None,
    ):
        """
        Constructor for the Connection class.

        Parameters:
        address: String - Server address. Default is "http://localhost:8000".
        apikey: String - API key for the connection. Default is None.
        workspace: String - Workspace for the connection. Default is None.
        username: String - username for the connection. Default is None.
        password: String - password for the connection. Default is None.
        """

        if os.environ.get("TIMEPLUS_SQLALCHEMY_SCHEMA") == "http":
            address = address.replace("https://", "http://")

        self.env = Environment().address(address)
        if workspace:
            self.env.workspace(workspace)

        if apikey is not None:
            self.env.apikey(apikey)

        if username is not None:
            self.env.username(username)

        if password is not None:
            self.env.password(password)

        self.closed = False
        self.cursors = []

    @check_closed
    def close(self):
        """Close the connection now."""
        self.closed = True
        for cursor in self.cursors:
            try:
                cursor.close()
            except Error:
                pass  # already closed

    @check_closed
    def commit(self):
        # no commit support
        pass

    @check_closed
    def rollback(self):
        # no rollback support
        pass

    @check_closed
    def cursor(self):
        """Return a new Cursor Object using the connection."""

        cursor = Cursor(self.env)
        self.cursors.append(cursor)  # when to delete older cursor?

        return cursor

    @check_closed
    def execute(self, operation, parameters=None):
        cursor = self.cursor()
        return cursor.execute(operation, parameters)

    def __enter__(self):
        return self.cursor()

    def __exit__(self, *exc):
        self.close()

    # internal method in a hacky way,
    # since some SQL is not exposed through API yet
    def _exist_table(self, name):
        stream = Stream(env=self.env).name(name)
        external_stream = ExternalStream(env=self.env).name(name)
        return stream.exist() or external_stream.exist()

    def _exist_view(self, name):
        view = View(env=self.env).name(name)
        return view.exist()

    def _get_table(self, name):
        try:
            return Stream(env=self.env).name(name).get()
        except:  # noqa: E722
            return ExternalStream(env=self.env).name(name).get()

    def _get_view(self, name):
        return View(env=self.env).name(name).get()

    def _list_table(self):
        streams = Stream(env=self.env).list()
        estreams = ExternalStream(env=self.env).list()

        return streams + estreams

    def _list_view(self):
        return View(env=self.env).list()


class Cursor(object):
    """Connection Cursor"""

    def __init__(self, env):
        """
        Constructor for the Cursor class.

        Parameters:
        env: Environment - The environment for the connection.
        """
        self.env = env
        self.closed = False
        self.description = []
        self._results = None
        self._is_streaming = None
        self.query = None
        self.header = None

        self.arraysize = 1

    # # refer to https://peps.python.org/pep-0249/#description
    # def description(self):
    #     return self.description

    @property
    @check_result
    @check_closed
    def rowcount(self):
        if self.description is None:
            # the statement returned no result set (DDL, INSERT)
            return -1
        # consume the iterator
        results = list(self._results)
        n = len(results)
        self._results = iter(results)
        return n

    @check_closed
    def close(self):
        """Close the cursor."""
        try:
            if self.query is not None and self.query.metadata().get("id"):
                self.query.cancel()
        finally:
            self.closed = True

    @check_closed
    def execute(self, operation, parameters=None):
        """
        Prepare and execute a database operation (query or command).

        Parameters:
        operation: String - SQL query or command.
        parameters: Dict - Parameters to insert into the query.
        """
        sql = apply_parameters(operation, parameters)
        try:
            self._analyze(sql)
            self._run_stream_query(sql)
        except ApiException as e:
            raise DatabaseError(str(e)) from e

        if self.description is None:
            # DDL and INSERT run on the server but return no result set
            self._results = iter(())
        else:
            self._results = self._stream_query_iter()
        return self

    def _analyze(self, sql):
        """Record whether the statement is streaming and what kind it is.

        This is informational only. An API key is not allowed to call the
        analyze endpoint (the server answers 401 or 403), so in that case the
        statement is simply run without it; the query itself still has to
        pass authentication.
        """
        self._is_streaming = None
        self._query_type = None
        try:
            analyze_result = Query(env=self.env).sql(query=sql).analyze()
        except ApiException as e:
            if e.status in (401, 403):
                return
            raise
        self._is_streaming = analyze_result.is_streaming
        self._query_type = analyze_result.query_type

    @check_closed
    def executemany(self, operation, seq_of_parameters=None):
        raise Error("`executemany` is not supported")

    @check_closed
    @check_result
    def fetchone(self):
        """
        Fetch the next row of a query result set, returning a single sequence,
        or `None` when no more data is available.
        """
        try:
            return self.next()
        except StopIteration:
            return None

    @check_result
    @check_closed
    def fetchmany(self, size=None):
        """
        Fetch the next set of rows of a query result, returning a sequence of
        sequences (e.g. a list of tuples). An empty sequence is returned when
        no more rows are available.
        """
        size = size or self.arraysize
        return list(itertools.islice(self._results, size))

    @check_result
    @check_closed
    def fetchall(self):
        """
        Fetch all (remaining) rows of a query result, returning them as a
        sequence of sequences (e.g. a list of tuples). Note that the cursor's
        arraysize attribute can affect the performance of this operation.
        """
        return list(self._results)

    @check_closed
    def setinputsizes(self, sizes):
        # not supported
        pass

    @check_closed
    def setoutputsizes(self, sizes):
        # not supported
        pass

    @check_closed
    def __iter__(self):
        return self

    @check_closed
    def __next__(self):
        return next(self._results)

    next = __next__

    def _run_stream_query(self, query):
        self.query = Query(env=self.env).sql(query=query).create()
        self.header = self.query.header()
        if not self.query.metadata():
            # the server sent no query event: the statement has no result set
            self.description = None
            return
        self.description = [
            (
                field["name"],  # name
                field["type"],  # type
                None,  # [display_size]
                None,  # [internal_size]
                None,  # [precision]
                None,  # [scale]
                False,  # [null_ok]
            )
            for field in self.header
        ]
        return

    def _stream_query_iter(self):
        field_names = [
            re.sub(r"[^a-zA-Z0-9]", "", field["name"]) for field in self.header
        ]
        keys = " ".join(field_names)
        for event in self.query.result():
            if event.event == "message":
                data = json.loads(event.data)
                for row in data:
                    Row = namedtuple(
                        "Row", keys, rename=True
                    )  # _tp_time will be renamed here
                    yield Row(*row)


def apply_parameters(operation, parameters):
    if not parameters:
        return operation

    escaped_parameters = {key: escape(value) for key, value in parameters.items()}
    return operation % escaped_parameters


def escape(value):
    """
    Function to escape values for a SQL query.

    Parameters:
    value: various types - The value to escape.

    Returns:
    String: The escaped value.
    """
    if value is None:
        return "NULL"
    elif isinstance(value, str):
        if value == "*":
            return value
        return "'{}'".format(value.replace("'", "''"))
    elif isinstance(value, bool):
        return "TRUE" if value else "FALSE"
    elif isinstance(value, (int, float)):
        return value
    elif isinstance(value, decimal.Decimal):
        return str(value)
    elif isinstance(value, datetime.datetime):
        return "'{}'".format(value.isoformat(sep=" "))
    elif isinstance(value, datetime.date):
        return "'{}'".format(value.isoformat())
    elif isinstance(value, (list, tuple)):
        return ", ".join(str(escape(element)) for element in value)
    raise ProgrammingError(
        "cannot use a value of type {} as a query parameter".format(
            type(value).__name__
        )
    )
