"""
robot_driver.py

Required Core:
 - Uses Playwright Python to automate a browser task.
 - Logs into https://www.saucedemo.com (test site), navigates, finds a product, and prints its price.
 - Includes retry/timeouts/error-handling so it won't crash on slow pages or missing elements.

Usage:
    python robot_driver.py
"""

import sys
import time
from typing import Optional

from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError

# Test site creds (public test site)
TEST_URL = "https://www.saucedemo.com"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"
PRODUCT_NAME = "Sauce Labs Backpack"

# product to search (on the site we'll look for this exact product name)
PRODUCT_NAME = "Sauce Labs Backpack"

# Configurable timeouts / retries
NAV_TIMEOUT_MS = 10000  # navigation / wait timeout in ms
MAX_RETRIES = 3
RETRY_DELAY_SECONDS = 2


class RobotError(Exception):
    pass


def safe_get_text(element) -> Optional[str]:
    """Return text content, or None if retrieving failed."""
    try:
        return element.inner_text().strip()
    except Exception:
        return None


def run_task():
    attempt = 0
    last_exception = None

    while attempt < MAX_RETRIES:
        attempt += 1
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=True)  # set headless=False for visual debugging
                context = browser.new_context()
                page = context.new_page()

                # 1) Go to URL
                print(f"[Attempt {attempt}] Navigating to {TEST_URL} ...")
                page.goto(TEST_URL, timeout=NAV_TIMEOUT_MS)

                # 2) Wait for login form
                try:
                    page.wait_for_selector("input#user-name", timeout=NAV_TIMEOUT_MS)
                    page.wait_for_selector("input#password", timeout=NAV_TIMEOUT_MS)
                except PlaywrightTimeoutError:
                    raise RobotError("Login form did not appear within timeout.")

                # 3) Type username / password and submit
                page.fill("input#user-name", USERNAME)
                page.fill("input#password", PASSWORD)
                page.click("input#login-button")

                # 4) Wait for inventory page to load
                try:
                    page.wait_for_selector("div.inventory_list", timeout=NAV_TIMEOUT_MS)
                except PlaywrightTimeoutError:
                    # maybe login failed — check for error message
                    if page.query_selector("h3[data-test='error']"):
                        err_text = safe_get_text(page.query_selector("h3[data-test='error']"))
                        raise RobotError(f"Login failed: {err_text}")
                    raise RobotError("Inventory page did not load after login.")

                # 5) Find product element by its name (this page lists products)
                # product item container: div.inventory_item
                product_elems = page.query_selector_all("div.inventory_item")
                if not product_elems:
                    raise RobotError("No products found on the inventory page.")

                found = False
                product_price = None
                for item in product_elems:
                    title_el = item.query_selector("div.inventory_item_name")
                    if not title_el:
                        continue
                    title = safe_get_text(title_el)
                    if title and title.strip().lower() == PRODUCT_NAME.lower():
                        price_el = item.query_selector("div.inventory_item_price")
                        product_price = safe_get_text(price_el) or "PRICE_NOT_FOUND"
                        found = True
                        break

                if not found:
                    # product not found; return a clear output
                    print(f"Fail: Product '{PRODUCT_NAME}' not found on the page.")
                    browser.close()
                    return 1

                # Close browser and print success
                browser.close()
                print(f"Success! Product '{PRODUCT_NAME}' found — Price: {product_price}")
                return 0

        except (PlaywrightTimeoutError, RobotError) as exc:
            last_exception = exc
            print(f"[Attempt {attempt}] Warning: {exc}")
            if attempt < MAX_RETRIES:
                print(f"Retrying in {RETRY_DELAY_SECONDS} seconds...")
                time.sleep(RETRY_DELAY_SECONDS)
            else:
                print("[ERROR] Max retries reached.")
        except Exception as exc:
            # unexpected
            last_exception = exc
            print(f"[Attempt {attempt}] Unexpected exception: {exc}")
            if attempt < MAX_RETRIES:
                print(f"Retrying in {RETRY_DELAY_SECONDS} seconds...")
                time.sleep(RETRY_DELAY_SECONDS)
            else:
                print("[ERROR] Max retries reached for unexpected error.")

    # If here, all retries failed
    print("Task failed. Last exception:", repr(last_exception))
    return 2


if __name__ == "__main__":
    exit_code = run_task()
    sys.exit(exit_code)
