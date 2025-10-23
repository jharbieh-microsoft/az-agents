import os
import urllib.parse
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright


# Load environment variables from .env if present (safe for local diagnostics)
load_dotenv()


def _build_ws_url_with_param(base: str, token: str, param_name: str) -> str:
    parsed = urllib.parse.urlparse(base)
    qs = urllib.parse.parse_qs(parsed.query)
    if any(k in qs for k in (param_name, "token", "access_token", "auth")):
        # still ensure OS param is present
        new_q = {k: v[0] for k, v in qs.items()}
        if "os" not in new_q:
            new_q["os"] = os.getenv("PLAYWRIGHT_OS", "Windows")
            new_query = urllib.parse.urlencode(new_q)
            new_parsed = parsed._replace(query=new_query)
            return urllib.parse.urlunparse(new_parsed)
        return base
    new_q = {k: v[0] for k, v in qs.items()}
    new_q[param_name] = token
    # add os param if missing
    if "os" not in new_q:
        new_q["os"] = os.getenv("PLAYWRIGHT_OS", "Windows")
    new_query = urllib.parse.urlencode(new_q)
    new_parsed = parsed._replace(query=new_query)
    return urllib.parse.urlunparse(new_parsed)


def _try_connect(ws_url: str, headers: dict | None = None):
    """Attempt to connect and return exception text if it fails.

    Do NOT include secrets in returned messages.
    """
    try:
        with sync_playwright() as p:
            browser = p.chromium.connect(ws_url, headers=headers) if headers else p.chromium.connect(ws_url)
            browser.close()
        return None
    except Exception as err:  # noqa: BLE001 - we just capture exception text for diagnostics
        return str(err)


def test_playwright_remote_connection_diagnostic():
    base = os.getenv("PLAYWRIGHT_WS_ENDPOINT")
    token = os.getenv("PLAYWRIGHT_WS_ENDPOINT_ACCESS_TOKEN")
    assert base, "Set PLAYWRIGHT_WS_ENDPOINT in environment"
    assert token, "Set PLAYWRIGHT_WS_ENDPOINT_ACCESS_TOKEN in environment"

    attempts = []

    # Try common query param names
    for param in ("access_token", "token", "playwright_access_token"):
        ws = _build_ws_url_with_param(base.strip(), token.strip(), param)
        err = _try_connect(ws)
        attempts.append((f"query:{param}", err))

    # Try Authorization header bearer
    bearer_headers = {"Authorization": f"Bearer {token.strip()}"}
    # Try header auth using base URL plus os param (some services expect OS in query)
    parsed = urllib.parse.urlparse(base.strip())
    qs = urllib.parse.parse_qs(parsed.query)
    if "os" not in qs:
        new_q = {k: v[0] for k, v in qs.items()}
        new_q["os"] = os.getenv("PLAYWRIGHT_OS", "Windows")
        new_query = urllib.parse.urlencode(new_q)
        new_parsed = parsed._replace(query=new_query)
        base_with_os = urllib.parse.urlunparse(new_parsed)
    else:
        base_with_os = base.strip()

    err = _try_connect(base_with_os, headers=bearer_headers)
    attempts.append(("header:Authorization", err))

    # Try header with Playwright-specific header names as another fallback
    pw_headers = {"Playwright-Access-Token": token.strip(), "x-playwright-access-token": token.strip()}
    err = _try_connect(base_with_os, headers=pw_headers)
    attempts.append(("header:Playwright-Access-Token", err))

    # Summarize results (without leaking token) and fail the test so the CI/logs show the messages.
    summary_lines = []
    for method, err in attempts:
        summary_lines.append(f"{method}: {'OK' if err is None else 'ERROR: ' + err}")

    # If any attempt succeeded, consider the diagnostic successful (pass) and print which one.
    for method, err in attempts:
        if err is None:
            # one method worked; test passes
            return

    # All failed — fail with a concise summary (no secrets)
    raise AssertionError("Playwright remote connection failed for all tested auth methods:\n" + "\n".join(summary_lines))
