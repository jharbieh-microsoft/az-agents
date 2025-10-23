import os
import urllib.parse
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright


def _build_ws_url(base: str, token: str) -> str:
    """Append the access token as a query param if the base URL doesn't already include a token-like param.

    This avoids accidentally duplicating tokens. Does not log or print the token.
    """
    parsed = urllib.parse.urlparse(base)
    qs = urllib.parse.parse_qs(parsed.query)

    # If the URL already contains a common token param, assume it's fine.
    if any(k in qs for k in ("token", "access_token", "auth")):
        return base

    # Append token as access_token by default
    new_q = {k: v[0] for k, v in qs.items()}
    new_q["access_token"] = token

    # Ensure an OS parameter is present; some Playwright Workspace endpoints require it.
    os_name = os.getenv("PLAYWRIGHT_OS", "Windows")
    if "os" not in new_q:
        new_q["os"] = os_name

    new_query = urllib.parse.urlencode(new_q)
    new_parsed = parsed._replace(query=new_query)
    return urllib.parse.urlunparse(new_parsed)


# Load environment variables from .env if present. This is safe: load_dotenv
# will not overwrite existing environment variables already set in the session.
load_dotenv()


def test_remote_playwright_workspace_connects_and_loads_example():
    """Connect to an Azure Playwright Workspace using an access token and verify a simple page load.

    Requires the following environment variables to be set (prefer CI secrets or a local `.env` file that is not committed):
      - PLAYWRIGHT_WS_ENDPOINT
      - PLAYWRIGHT_WS_ENDPOINT_ACCESS_TOKEN
    """
    base = os.getenv("PLAYWRIGHT_WS_ENDPOINT")
    token = os.getenv("PLAYWRIGHT_WS_ENDPOINT_ACCESS_TOKEN")
    assert base, "Set PLAYWRIGHT_WS_ENDPOINT in environment"
    assert token, "Set PLAYWRIGHT_WS_ENDPOINT_ACCESS_TOKEN in environment"

    # Try several common auth delivery methods and use the first that succeeds.
    param_names = ("access_token", "token", "playwright_access_token")
    connected = False

    with sync_playwright() as p:
        # 1) Try query param variants (each includes os param via _build_ws_url)
        for param in param_names:
            # build a ws url with requested param name
            parsed_base = urllib.parse.urlparse(base.strip())
            qs = urllib.parse.parse_qs(parsed_base.query)
            new_q = {k: v[0] for k, v in qs.items()}
            new_q[param] = token.strip()
            if "os" not in new_q:
                new_q["os"] = os.getenv("PLAYWRIGHT_OS", "Windows")
            new_query = urllib.parse.urlencode(new_q)
            ws_candidate = urllib.parse.urlunparse(parsed_base._replace(query=new_query))
            try:
                browser = p.chromium.connect(ws_candidate)
                connected = True
                break
            except Exception:
                continue

        # 2) Try Playwright-specific headers
        if not connected:
            headers = {"Playwright-Access-Token": token.strip(), "x-playwright-access-token": token.strip()}
            try:
                browser = p.chromium.connect(_build_ws_url(base.strip(), token.strip()), headers=headers)
                connected = True
            except Exception:
                connected = False

        # 3) Try Authorization: Bearer header with os param on URL
        if not connected:
            parsed = urllib.parse.urlparse(base.strip())
            qs = urllib.parse.parse_qs(parsed.query)
            new_q = {k: v[0] for k, v in qs.items()}
            if "os" not in new_q:
                new_q["os"] = os.getenv("PLAYWRIGHT_OS", "Windows")
            new_query = urllib.parse.urlencode(new_q)
            base_with_os = urllib.parse.urlunparse(parsed._replace(query=new_query))
            bearer_headers = {"Authorization": f"Bearer {token.strip()}"}
            try:
                browser = p.chromium.connect(base_with_os, headers=bearer_headers)
                connected = True
            except Exception:
                connected = False

        if not connected:
            raise AssertionError("Could not connect to Playwright Workspace with available auth methods")

        page = browser.new_page()
        page.goto("https://microsoft.com", timeout=30_000)
        assert "Microsoft" in page.title()
        browser.close()