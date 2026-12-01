from playwright.sync_api import sync_playwright, expect

with sync_playwright() as playwright:
    chromium = playwright.chromium.launch(headless=False)
    page = chromium.new_page()

    page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration")

    registration_button = page.locator('//button[@data-testid="registration-page-registration-button"]')
    expect(registration_button).to_be_disabled()

    registration_email_input = page.locator('//div[@data-testid="registration-form-email-input"]//input')
    registration_email_input.fill('user.name@gmail.com')

    registration_username_input = page.locator('//div[@data-testid="registration-form-username-input"]//input')
    registration_username_input.fill('username')

    registration_password_input = page.locator('//div[@data-testid="registration-form-password-input"]//input')
    registration_password_input.fill('password')

    expect(registration_button).not_to_be_disabled()

    page.wait_for_timeout(3000)
