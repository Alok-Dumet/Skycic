# Python Client Behavior

How `opensky_api.py` actually behaves — the details that matter when writing a
robust polling loop.

## Success vs. failure: None, `[]`, or raise

`_get_json` (the shared request helper) does this:

- **HTTP 200** → returns parsed JSON. Method wraps it in the return type.
- **HTTP 404** with `empty_on_404=True` (all flight endpoints) → returns `[]`.
- **Any other status** (400, 403, 429, 5xx…) → logs at debug, returns **`None`**.
- **Network error** (timeout, connection drop) → **not caught**; the underlying
  `requests` exception **propagates** to the caller.

So there are two distinct failure paths to handle:

| Situation | What you get |
|-----------|--------------|
| Rate-limited (429), bad request (400), server error (5xx) | return value is `None` |
| Timeout / connection reset / DNS failure | raises `requests.exceptions.RequestException` |

A polling loop needs `if states is None: ...` **and** a `try/except
requests.exceptions.RequestException` around the call.

## Timeouts

Every request uses `timeout=15.0` (both `_get_json` and the token refresh). You
do **not** need to pass your own timeout — but a timeout still raises, so it's
caught by the network-error path above.

## Client-side rate gate

Before each `get_states` / `get_my_states`, `_check_rate_limit` compares now
against the last successful call for that method:

- `get_states`: min **10 s** anonymous, **5 s** authenticated.
- `get_my_states`: min **0 s** anonymous (n/a — needs auth), **1 s** authenticated.

If you call too soon it logs "Blocking request due to rate limit" and returns
**`None`** — *without* hitting the network. This is separate from the server's
429; both surface as `None`.

## Empty airspace

`OpenSkyStates` normalizes a `null` states array to `[]`. A successful call with
no aircraft returns a valid object with `states == []`, **not** `None`. So `None`
unambiguously means failure, never "no flights."

## Sessions & lifecycle

The client holds a `requests.Session`. Preferred usage is a context manager so
the connection pool is closed:

```python
with OpenSkyApi(token_manager=tm) as api:
    states = api.get_states()
```

For a long-running loop, either use the `with` block around the whole loop or
call `api.close()` when done.
