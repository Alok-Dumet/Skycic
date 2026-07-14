# Authentication

OpenSky uses **only** the OAuth2 *client-credentials* flow. Username/password
basic auth is no longer accepted. No credentials → anonymous access (harsher
rate limits, see [02-rate-limits.md](02-rate-limits.md)).

## The flow

1. Log in to your OpenSky account → Account page.
2. Create an API client → get `client_id` and `client_secret`.
3. Exchange those for a short-lived **access token**.
4. Send the token as `Authorization: Bearer <token>` on every request.

Tokens expire after **30 minutes**. A `401 Unauthorized` means the token
expired — fetch a new one and retry.

## Credentials file

The OpenSky account page produces a JSON file with these keys:

```json
{"clientId": "my-client", "clientSecret": "s3cr3t"}
```

> Keep this file out of git. In this project it's `credentials.json` and is
> already covered by `.gitignore`.

## Providing credentials to the client

Three ways, in order of precedence:

1. Pass a pre-built `TokenManager` via `token_manager=`.
2. Pass `client_id=` and `client_secret=` directly.
3. Pass nothing → anonymous.

```python
from opensky_api import OpenSkyApi, TokenManager

tm = TokenManager.from_json_file("credentials.json")
api = OpenSkyApi(token_manager=tm)
```

## TokenManager

Handles the token lifecycle automatically — you never fetch or refresh tokens
yourself.

- `from_json_file(path)` — build one from the credentials JSON (reads
  `clientId` / `clientSecret`).
- `get_token()` — returns a valid token, refreshing lazily on first use and
  whenever the current token is within `TOKEN_REFRESH_MARGIN` (30 s) of expiry.
- `auth_headers()` — returns `{"Authorization": "Bearer <token>"}`.

The client calls `auth_headers()` internally before each request and updates the
session header, so token refresh is transparent.
