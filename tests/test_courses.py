from playwright.sync_api import sync_playwright, expect
import pytest

@pytest.mark.courses
@pytest.mark.regression
def test_empty_courses_list():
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

        page.wait_for_timeout(5000)

        context.storage_state(path='browser-state-courses.json')

    with (sync_playwright() as playwright):
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context(storage_state='browser-state-courses.json')
        page = context.new_page()

        page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses")

        check_title = page.locator('//h6[@data-testid="courses-list-toolbar-title-text"]')
        expect(check_title).to_be_visible()
        expect(check_title).to_have_text("Courses")

        check_empty_view_icon = page.locator('svg[data-testid="courses-list-empty-view-icon"]')
        expect(check_empty_view_icon).to_be_visible()

        empty_view_title = page.locator('//h6[@data-testid="courses-list-empty-view-title-text"]')
        expect(empty_view_title).to_be_visible()
        expect(empty_view_title).to_have_text("There is no results")

        empty_view_description = page.locator('//p[@data-testid="courses-list-empty-view-description-text"]')
        expect(empty_view_description).to_be_visible()
        expect(empty_view_description).to_have_text("Results from the load test pipeline will be displayed here")


        page.wait_for_timeout(3000)