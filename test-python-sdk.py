#!/usr/bin/env python3
"""Read-only check of the generated Python client against the live API: WEBROBOT_API_KEY=key_id:secret python3 test-python-sdk.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "python-sdk"))
import webrobot  # noqa: E402

config = webrobot.Configuration(api_key={"ApiKey": os.environ["WEBROBOT_API_KEY"]})
with webrobot.ApiClient(config) as client:
    api = webrobot.DefaultApi(client)
    assert api.get_current_user(), "no user returned"
    assert isinstance(api.get_all_projects(), list), "projects is not a list"
    assert api.packs()["packages"], "no credit packs returned"
print("OK", webrobot.__version__)
