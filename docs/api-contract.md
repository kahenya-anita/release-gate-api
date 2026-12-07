# Blog status API contract

## Endpoints

| Request | Response |
|---|---|
| `GET /health` | `200` with `{"status": "ok"}` |
| `GET /posts/<id>/status` | `200` with `{"post_id": "<id>", "status": "<public status>"}` |
| `GET /posts/<id>/status` for a post that does not exist | `404` |

## Public status

The editorial tool stores a review state for each post. The API reports a public status to readers.

| Review state | Public status |
|---|---|
| `draft` | `draft` |
| `approved` | `published` |
| `live` | `published` |

A post an editor has approved is visible to readers, so it reports as `published`.

Any review state not listed here reports as `unknown`.
