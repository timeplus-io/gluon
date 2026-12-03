import swagger_client

# A self-hosted Timeplus Enterprise serves its API on port 8000, in a
# workspace named "default".
DEFAULT_ADDRESS = "http://localhost:8000"
DEFAULT_WORKSPACE = "default"


class Environment:
    def __init__(self):
        """Constructor"""
        self._configuration = swagger_client.Configuration()
        self._workspace = DEFAULT_WORKSPACE
        self._address = DEFAULT_ADDRESS
        self._configuration.host = f"{self._address}/{self._workspace}/api"

    def apikey(self, key):
        """
        Method to set the API key for the connection.

        Timeplus Enterprise 3.5 and later can create API keys (they start
        with "tpk_"). A key runs as the user who created it, limited to its
        scopes: running SQL (`Query`, the DB API and SQLAlchemy) and ingesting
        into streams (`Stream.ingest`). Other REST endpoints do not accept a
        key; use `username()` and `password()` for those.

        Parameters:
        key: String - API key for the connection.

        Returns:
        Environment: The current Environment instance.
        """
        if not isinstance(key, str) or not key.strip():
            raise ValueError("The apikey should be a non-empty string")
        self._configuration.api_key["X-Api-Key"] = key
        return self

    def workspace(self, name):
        """
        Method to set the workspace for the connection.

        Parameters:
        name: String - Workspace name. Timeplus Enterprise uses "default".

        Returns:
        Environment: The current Environment instance.
        """
        self._workspace = name
        self._configuration.host = f"{self._address}/{self._workspace}/api"
        return self

    def address(self, url):
        """
        Method to set the address for the connection.

        Parameters:
        url: String - Server address.

        Returns:
        Environment: The current Environment instance.
        """
        self._address = url.rstrip("/")
        if self._workspace:
            self._configuration.host = f"{self._address}/{self._workspace}/api"
        else:
            self._configuration.host = f"{self._address}/api"
        return self

    def username(self, value):
        """
        Method to set the username for the connection.

        Parameters:
        value: String - username.

        Returns:
        Environment: The current Environment instance.
        """
        self._configuration.username = value
        return self

    def password(self, value):
        """
        Method to set the password for the connection.

        Parameters:
        value: String - user password.

        Returns:
        Environment: The current Environment instance.
        """
        self._configuration.password = value
        return self

    def _conf(self):
        """Internal method to get the current configuration."""
        return self._configuration
