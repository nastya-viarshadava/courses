from playwright.sync_api import expect, Page
import pytest

@pytest.mark.courses
@pytest.mark.regression
def test_empty_courses_list(chromium_page_with_state: Page):

    chromium_page_with_state.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses")

    check_title = chromium_page_with_state.locator('//h6[@data-testid="courses-list-toolbar-title-text"]')
    expect(check_title).to_be_visible()
    expect(check_title).to_have_text("Courses")

    check_empty_view_icon = chromium_page_with_state.locator('svg[data-testid="courses-list-empty-view-icon"]')
    expect(check_empty_view_icon).to_be_visible()

    empty_view_title = chromium_page_with_state.locator('//h6[@data-testid="courses-list-empty-view-title-text"]')
    expect(empty_view_title).to_be_visible()
    expect(empty_view_title).to_have_text("There is no results")

    empty_view_description = chromium_page_with_state.locator('//p[@data-testid="courses-list-empty-view-description-text"]')
    expect(empty_view_description).to_be_visible()
    expect(empty_view_description).to_have_text("Results from the load test pipeline will be displayed here")


    chromium_page_with_state.wait_for_timeout(3000)