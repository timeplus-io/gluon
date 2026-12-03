import os
from sqlalchemy import create_engine, text

from urllib.parse import urlparse

from sqlalchemy.engine import URL

# Connection settings. Authenticate with a username and password, or with an
# API key (Timeplus Enterprise 3.5 and later).
address = os.environ.get("TIMEPLUS_HOST", "http://localhost:8000")
workspace = os.environ.get("TIMEPLUS_WORKSPACE", "default")
username = os.environ.get("TIMEPLUS_USERNAME")
password = os.environ.get("TIMEPLUS_PASSWORD")
api_key = os.environ.get("TIMEPLUS_API_KEY")

url = urlparse(address)
port = url.port or (443 if url.scheme == "https" else 80)
# URL.create escapes special characters in the password; "scheme" selects http or https
if api_key:
    # API key: needs the query scope. Table reflection is not available with a key.
    engine_url = URL.create(
        "timeplus", password=api_key, host=url.hostname, port=port, database=workspace, query={"scheme": url.scheme}
    )
else:
    # username and password
    engine_url = URL.create(
        "timeplus",
        username=username,
        password=password,
        host=url.hostname,
        port=port,
        database=workspace,
        query={"scheme": url.scheme},
    )
engine = create_engine(engine_url)

# select basic types
with engine.connect() as conn:
    result = conn.execute(text(
        "select 1, 1.5, 'abc' , true, false, today(), now(), now64(), 1=2, 1<>2, uuid()"))
    for row in result:
        print(row)

# select compsite types : array, tuple
with engine.connect() as conn:
    result = conn.execute(text(
        "select [1,2,3], (1, 'abc', 1.2)"))
    for row in result:
        print(row)

# select compsite types : map
with engine.connect() as conn:
    result = conn.execute(text(
        "SELECT cast(([1, 2, 3], ['a', 'b', 'c']), 'map(int, string)') AS map"))
    for row in result:
        print(row)
