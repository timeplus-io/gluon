import os
import traceback
from pprint import pprint

from timeplus import Query, Environment

# Connection settings. Authenticate with a username and password, or with an
# API key (Timeplus Enterprise 3.5 and later).
address = os.environ.get("TIMEPLUS_HOST", "http://localhost:8000")
workspace = os.environ.get("TIMEPLUS_WORKSPACE", "default")
username = os.environ.get("TIMEPLUS_USERNAME")
password = os.environ.get("TIMEPLUS_PASSWORD")
api_key = os.environ.get("TIMEPLUS_API_KEY")

env = Environment().address(address).workspace(workspace)
if api_key:
    # API key. Note: a key can only run SQL and ingest, so the calls below that
    # analyze SQL are answered with 403. Use a username and
    # password for those, or do the same in SQL (see query.py).
    env.apikey(api_key)
else:
    # username and password
    env.username(username).password(password)

try:
    analyze_result = Query(env=env).sql(query="SELECT * FROM car_live_data").analyze()
    pprint(f"query type is {analyze_result.query_type}")
    pprint(f"is streaming query? {analyze_result.is_streaming}")

except Exception as e:
    pprint(e)
    traceback.print_exc()
