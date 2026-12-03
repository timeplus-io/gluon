import os
from timeplus.dbapi import connect

from urllib.parse import urlparse

# Connection settings. Authenticate with a username and password, or with an
# API key (Timeplus Enterprise 3.5 and later).
address = os.environ.get("TIMEPLUS_HOST", "http://localhost:8000")
workspace = os.environ.get("TIMEPLUS_WORKSPACE", "default")
username = os.environ.get("TIMEPLUS_USERNAME")
password = os.environ.get("TIMEPLUS_PASSWORD")
api_key = os.environ.get("TIMEPLUS_API_KEY")

url = urlparse(address)
port = url.port or (443 if url.scheme == "https" else 80)
if api_key:
    # API key: needs the query scope (or sql, to run DDL and INSERT)
    conn = connect(host=url.hostname, port=port, scheme=url.scheme, path=workspace, password=api_key)
else:
    # username and password
    conn = connect(
        host=url.hostname, port=port, scheme=url.scheme, path=workspace, user=username, password=password
    )
cursor = conn.execute("select * from table(car_live_data) limit 5")

next = cursor.next()
print(f"next is {next}")

row1 = cursor.fetchone()
print(f"row one is {row1}")

rows = cursor.fetchmany(3)
print("fetch multiple rows")
for row in rows:
    print(row)

# in case run following code, it will not stop due to streaming query
# for row in cursor:
#     pprint(row)

cursor = conn.execute("select 1<>2")
for row in cursor:
    print(row)
