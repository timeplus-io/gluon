import os
import traceback
from pprint import pprint

from timeplus import Stream, Environment

# Connection settings. Authenticate with a username and password, or with an
# API key (Timeplus Enterprise 3.5 and later).
address = os.environ.get("TIMEPLUS_HOST", "http://localhost:8000")
workspace = os.environ.get("TIMEPLUS_WORKSPACE", "default")
username = os.environ.get("TIMEPLUS_USERNAME")
password = os.environ.get("TIMEPLUS_PASSWORD")
api_key = os.environ.get("TIMEPLUS_API_KEY")

env = Environment().address(address).workspace(workspace)
if api_key:
    # API key: needs the ingest scope. Note: a key can ingest but cannot create or
    # delete the stream through this wrapper (403); create it first with SQL or
    # with a username and password.
    env.apikey(api_key)
else:
    # username and password
    env.username(username).password(password)

try:
    # create a new stream
    stream = (
        Stream(env=env)
        .name("test_ingest")
        .column("a", "integer")
        .column("b", "string")
        # .create()
    )

    payload = """
    {"a":2,"b":"hello"}
    {"a":1,"b":"world"}
    """

    stream.ingest(payload=payload, format="streaming")
    # stream.delete()
except Exception as e:
    pprint(e)
    traceback.print_exc()
