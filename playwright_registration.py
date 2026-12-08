from playwright.sync_api import sync_playwright, expect

with (sync_playwright() as playwright):
    chromium = playwright.chromium.launch(headless=False)
    page = chromium.new_page()

    page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration")

    registration_email_input = page.locator('//div[@data-testid="registration-form-email-input"]//input')
    registration_email_input.fill('user.name@gmail.com')

    registration_username_input = page.locator('//div[@data-testid="registration-form-username-input"]//input')
    registration_username_input.fill('username')

    registration_password_input = page.locator('//div[@data-testid="registration-form-password-input"]//input')
    registration_password_input.fill('password')

    registration_button = page.locator('//button[@data-testid="registration-page-registration-button"]')
    registration_button.click()

    expect(page).to_have_url("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/dashboard")
    dashboard_title = page.locator('//h6[@data-testid="dashboard-toolbar-title-text"]')
    expect(dashboard_title).to_be_visible()
    expect(dashboard_title).to_have_text('Dashboard')

    page.wait_for_timeout(3000)