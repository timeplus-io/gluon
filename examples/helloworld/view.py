import os
import traceback
from pprint import pprint

from timeplus import View, Environment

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
    # create, list, get and delete views are answered with 403. Use a username and
    # password for those, or do the same in SQL (see query.py).
    env.apikey(api_key)
else:
    # username and password
    env.username(username).password(password)
view_name = "test_view"


def clean():
    try:
        View(env=env).name(view_name).delete()
    except Exception:
        pass


clean()


try:
    # list all views
    view_list = View(env=env).list()
    pprint(f"there are {len(view_list)} views ")

    # create a new view
    view = (
        View(env=env)
        .name(view_name)
        .query("select * from car_live_data where cid = 'c00001'")
        .create()
    )

    view_list = View(env=env).list()
    pprint(f"there are {len(view_list)} views ")
    pprint(f"view is are {view.metadata()} ")

    clean()

    # create a new materialized view
    view = (
        View(env=env)
        .name(view_name)
        .query("select * from car_live_data where cid = 'c00001'")
        .materialized(True)
        .create()
    )

    view_list = View(env=env).list()
    pprint(f"there are {len(view_list)} views ")
    pprint(f"mv is are {view.metadata()} ")

    clean()
    view_list = View(env=env).list()
    pprint(f"there are {len(view_list)} views ")


except Exception as e:
    pprint(e)
    traceback.print_exc()
