from playwright.sync_api import sync_playwright
import pytest

@pytest.mark.regression
@pytest.mark.registration
def test_successful_registration():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration")

        registration_email_input = page.locator('//div[@data-testid="registration-form-email-input"]//input')
        registration_email_input.fill('user.name@gmail.com')

        registration_username_input = page.locator('//div[@data-testid="registration-form-username-input"]//input')
        registration_username_input.fill('username')

        registration_password_input = page.locator('//div[@data-testid="registration-form-password-input"]//input')
        registration_password_input.fill('password')

        registration_button = page.locator('//button[@data-testid="registration-page-registration-button"]')
        registration_button.click()

        context.storage_state(path='browser-state.json')

    with (sync_playwright() as playwright):
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context(storage_state='browser-state.json')
        page = browser.new_page()

        page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/dashboard")

        page.wait_for_timeout(3000)