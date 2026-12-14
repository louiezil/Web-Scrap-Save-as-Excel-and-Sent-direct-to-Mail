from playwright.sync_api import sync_playwright
import logging


def scrapping():
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36"
            )
            page = context.new_page()
            page.set_default_navigation_timeout(timeout=30000)
            page.goto(
                "https://www.galeria.de/herren/schuhe/sneaker",
                wait_until="domcontentloaded",
            )
            data = page.content()
            if not data:
                logging.warning("No data Found...")
                return None
            return data

    except Exception:
        logging.exception("scrapping Error")
        return None


if __name__ == "__main__":
    scrapping()
