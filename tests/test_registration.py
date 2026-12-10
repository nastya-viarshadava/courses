from pages.registration_page import RegistrationPage
from pages.dashboard_page import DashboardPage
import pytest

@pytest.mark.regression
@pytest.mark.registration
@pytest.mark.parametrize(
    "email, username, password",
    [
        ("username1@gmail.com", "username1", "password")
    ]
)

def test_successful_registration(registration_page: RegistrationPage, dashboard_page: DashboardPage, email: str, username: str, password: str):

    registration_page.visit("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration")
    registration_page.fill_registration_input(email=email, username=username, password=password)
    registration_page.click_registration_button()

    dashboard_page.check_visible_dashboard_title()

    # registration_email_input = chromium_page.locator('//div[@data-testid="registration-form-email-input"]//input')
    # registration_email_input.fill('user.name@gmail.com')
    #
    # registration_username_input = chromium_page.locator('//div[@data-testid="registration-form-username-input"]//input')
    # registration_username_input.fill('username')
    #
    # registration_password_input = chromium_page.locator('//div[@data-testid="registration-form-password-input"]//input')
    # registration_password_input.fill('password')
    #
    # registration_button = chromium_page.locator('//button[@data-testid="registration-page-registration-button"]')
    # registration_button.click()

    # dashboard_title = chromium_page.locator('//h6[@data-testid="dashboard-toolbar-title-text"]')
    # expect(dashboard_title).to_be_visible()

