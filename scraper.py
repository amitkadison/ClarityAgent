"""
Web Scraper Module
Uses Playwright to capture screenshots and HTML content from web pages.
"""

from playwright.sync_api import sync_playwright


def capture_page(url: str) -> dict:
    """
    Captures a screenshot and HTML content from a given URL.

    Args:
        url: The URL to capture

    Returns:
        dict with 'screenshot_path' and 'html_content', or 'error' if failed
    """
    try:
        with sync_playwright() as p:
            # Launch headless browser
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            # Set viewport for consistent screenshots
            page.set_viewport_size({"width": 1280, "height": 720})

            # Navigate to URL and wait for network idle
            page.goto(url, wait_until="networkidle", timeout=30000)

            # Take screenshot
            screenshot_path = "screenshot.png"
            page.screenshot(path=screenshot_path, full_page=True)

            # Get HTML content
            html_content = page.content()

            browser.close()

            return {
                "screenshot_path": screenshot_path,
                "html_content": html_content
            }

    except Exception as e:
        return {
            "error": str(e),
            "screenshot_path": None,
            "html_content": None
        }


# For testing
if __name__ == "__main__":
    result = capture_page("https://example.com")
    print(result)
