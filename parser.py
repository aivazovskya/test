# parser.py
from playwright.sync_api import sync_playwright, TimeoutError

def get_initial_html_and_screenshot():
    """
    Loads the initial page, takes a screenshot, and prints the HTML for analysis.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            # Set a common desktop viewport to avoid mobile versions of the site
            page.set_viewport_size({"width": 1920, "height": 1080})
            
            print("Navigating to the page...")
            page.goto("https://loads.ati.su/", wait_until='domcontentloaded', timeout=60000)
            
            print("Waiting for 5 seconds for the page to settle...")
            # Wait for dynamic elements to load
            page.wait_for_timeout(5000)
            
            print("Taking screenshot...")
            page.screenshot(path="initial_page_load.png")
            
            print("Retrieving HTML content and saving to file...")
            html = page.content()
            with open("ati_su_page.html", "w", encoding="utf-8") as f:
                f.write(html)
            print("HTML content saved to ati_su_page.html")
            
        except TimeoutError as e:
            print(f"A timeout error occurred during page load: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
        finally:
            print("Closing browser.")
            browser.close()

if __name__ == '__main__':
    get_initial_html_and_screenshot()