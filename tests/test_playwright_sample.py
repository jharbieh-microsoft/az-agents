# tests/test_playwright_sample.py
def test_homepage_title(page):
    # use pytest-playwright fixture `page`
    page.goto("https://microsoft.com")
    assert "Microsoft" in page.title()