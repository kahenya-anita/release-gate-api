from posts.status import map_status


def test_draft_stays_draft():
    assert map_status("draft") == "draft"


def test_live_is_published():
    assert map_status("live") == "published"


def test_unrecognised_state_is_unknown():
    assert map_status("archived") == "unknown"
