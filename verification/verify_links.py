from playwright.sync_api import sync_playwright
import os

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Absolute path to the file
        filepath = os.path.abspath("GDC competition/contact.html")
        page.goto(f"file://{filepath}")

        # Wait for the cards to be visible
        page.wait_for_selector(".social-card")

        # Take a screenshot of the social links area
        # I'll take a full page screenshot to see everything
        page.screenshot(path="verification/contact_page.png", full_page=True)

        # Also verify programmatically that the attributes are present
        links = page.locator(".card-footer a").all()
        print(f"Found {len(links)} social links.")

        for i, link in enumerate(links):
            href = link.get_attribute("href")
            rel = link.get_attribute("rel")
            target = link.get_attribute("target")

            print(f"Link {i+1}: {href}")
            print(f"  rel: {rel}")
            print(f"  target: {target}")

            # Verify the icon and screen reader text exist inside
            if link.locator(".fa-arrow-up-right-from-square").count() > 0:
                print("  Icon found.")
            else:
                print("  Icon NOT found.")

            if link.locator(".visually-hidden").count() > 0:
                print("  SR text found.")
            else:
                print("  SR text NOT found.")

        browser.close()

if __name__ == "__main__":
    run()
