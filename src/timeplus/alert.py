from pprint import pprint
import swagger_client
from swagger_client.rest import ApiException

from . import unlisted
from .error import raise_if_endpoint_missing


class Alert:
    def __init__(self, env):
        """
        Initializes the Alert object with the provided environment.

        Args:
        env: The environment in which the view operates.
        """
        self._env = env
        self._configuration = self._env._conf()
        self._api_client = swagger_client.ApiClient(self._configuration)

    def list(self):
        """
        Fetches a list of all Alerts.

        The alert endpoints are no longer part of the Timeplus REST API; a
        server without them makes this raise `EndpointNotFoundError`.

        Returns:
        List: A list of all Alerts, each a dict.

        Raises:
        ApiException: If an error occurs during the API call.
        """
        try:
            list_response = unlisted.call_endpoint(
                self._api_client, "GET", "/v1beta2/alerts", response_type="list[object]"
            )
            return list_response
        except ApiException as e:
            raise_if_endpoint_missing(e, "listing alerts")
            pprint("Exception when calling GET /v1beta2/alerts: %s\n" % e)
            raise e
