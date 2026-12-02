
from playwright.sync_api import sync_playwright
import os


def before_all(context):
    context.playwright = sync_playwright().start()

    context.browser = context.playwright.chromium.launch(
        headless=False
    )


def before_scenario(context, scenario):
    context.page = context.browser.new_page()


def after_scenario(context, scenario):

    # Take screenshot if scenario fails
    if scenario.status == "failed":
        os.makedirs("reports/screenshots", exist_ok=True)

        screenshot_name = scenario.name.replace(" ", "_")

        context.page.screenshot(
            path=f"reports/screenshots/{screenshot_name}.png"
        )

    context.page.close()


def after_all(context):
    context.browser.close()
    context.playwright.stop()
