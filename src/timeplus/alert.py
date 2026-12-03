from pprint import pprint
import swagger_client
from swagger_client.rest import ApiException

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
        self._api_instance = swagger_client.AlertsV1beta2Api(
            swagger_client.ApiClient(self._configuration)
        )

    def list(self):
        """
        Fetches a list of all Alerts.

        Returns:
        List: A list of all Alerts.

        Raises:
        ApiException: If an error occurs during the API call.
        """
        try:
            list_response = self._api_instance.v1beta2_alerts_get()
            return list_response
        except ApiException as e:
            raise_if_endpoint_missing(e, "listing alerts")
            pprint(
                "Exception when calling AlertsV1beta2Api->v1beta2_alerts_get: %s\n" % e
            )
            raise e
