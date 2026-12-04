from playwright.sync_api import Page, expect
import pytest

@pytest.mark.regression
@pytest.mark.registration
def test_successful_registration(chromium_page: Page):
    chromium_page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration")

    registration_email_input = chromium_page.locator('//div[@data-testid="registration-form-email-input"]//input')
    registration_email_input.fill('user.name@gmail.com')

    registration_username_input = chromium_page.locator('//div[@data-testid="registration-form-username-input"]//input')
    registration_username_input.fill('username')

    registration_password_input = chromium_page.locator('//div[@data-testid="registration-form-password-input"]//input')
    registration_password_input.fill('password')

    registration_button = chromium_page.locator('//button[@data-testid="registration-page-registration-button"]')
    registration_button.click()

    dashboard_title = chromium_page.locator('//h6[@data-testid="dashboard-toolbar-title-text"]')
    expect(dashboard_title).to_be_visible()

