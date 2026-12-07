def build_ping_payload(feed_url):
    return {"feed": feed_url, "state": "queued"}
