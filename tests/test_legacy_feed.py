import os

import requests

from feeds.ping import build_ping_payload


def test_legacy_feed_ping():
    endpoint = os.getenv("FEED_PING_ENDPOINT", "")
    if not endpoint:
        payload = build_ping_payload("https://blog.example/feed")
        assert payload["state"] == "queued"
        return
    response = requests.get(endpoint, timeout=2)
    assert response.status_code == 200
