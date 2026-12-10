from playwright.sync_api import Page, expect
from pages.base_page import BasePage

class CoursesListPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

        self.courses_title = page.locator('//h6[@data-testid="courses-list-toolbar-title-text"]')
        self.create_course_button = page.locator('//button[@data-testid="courses-list-toolbar-create-course-button"]')

        self.course_title = page.locator('//h6[@data-testid="course-widget-title-text"]')
        self.course_image = page.locator('//img[@data-testid="course-preview-image"]')
        self.course_max_score_text = page.locator('//p[@data-testid="course-max-score-info-row-view-text"]')
        self.course_min_score_text = page.locator('//p[@data-testid="course-min-score-info-row-view-text"]')
        self.course_estimated_time_text = page.locator('//p[@data-testid="course-estimated-time-info-row-view-text"]')

        self.course_menu_button = page.locator('//button[@data-testid="course-view-menu-button"]')
        self.course_edit_menu_item = page.locator('//li[@data-testid="course-view-edit-menu-item"]')
        self.course_delete_menu_item = page.locator('//li[@data-testid="course-view-delete-menu-item"]')

        self.empty_view_icon = page.locator('courses-list-empty-view-icon')
        self.empty_view_title = page.locator('courses-list-empty-view-title-text')
        self.empty_view_description = page.locator('courses-list-empty-view-description-text')

        self.empty_view_icon = page.locator('svg[data-testid="courses-list-empty-view-icon"]')
        self.empty_view_title = page.locator('//h6[@data-testid="courses-list-empty-view-title-text"]')
        self.empty_view_description = page.locator('//p[@data-testid="courses-list-empty-view-description-text"]')

    def check_visible_courses_title(self):
        expect(self.courses_title).to_be_visible()
        expect(self.courses_title).to_have_text("Courses")

    def check_visible_empty_view(self):
        expect(self.empty_view_icon).to_be_visible()

        expect(self.empty_view_title).to_be_visible()
        expect(self.empty_view_title).to_have_text('There is no results')

        expect(self.empty_view_description).to_be_visible()
        expect(self.empty_view_description).to_have_text(
            'Results from the load test pipeline will be displayed here'
        )

    def check_visible_create_course_button(self):
        expect(self.create_course_button).to_be_visible()

    def click_create_course_button(self):
        self.create_course_button.click()

    def check_visible_course_card(
            self,
            index: int,
            title: str,
            max_score: str,
            min_score: str,
            estimated_time: str
    ):
        expect(self.course_image.nth(index)).to_be_visible()

        expect(self.course_title.nth(index)).to_be_visible()
        expect(self.course_title.nth(index)).to_have_text(title)

        expect(self.course_max_score_text.nth(index)).to_be_visible()
        expect(self.course_max_score_text.nth(index)).to_have_text(f"Max score: {max_score}")

        expect(self.course_min_score_text.nth(index)).to_be_visible()
        expect(self.course_min_score_text.nth(index)).to_have_text(f"Min score: {min_score}")

        expect(self.course_estimated_time_text.nth(index)).to_be_visible()
        expect(self.course_estimated_time_text.nth(index)).to_have_text(
            f"Estimated time: {estimated_time}"
        )

    def click_edit_course(self, index: int):
        self.course_menu_button.nth(index).click()

        # После нажатия на кнопку меню обязательно проверяем, что меню открылась и меню айтем виден
        expect(self.course_edit_menu_item.nth(index)).to_be_visible()
        self.course_edit_menu_item.nth(index).click()

    def click_delete_course(self, index: int):
        self.course_menu_button.nth(index).click()

        expect(self.course_delete_menu_item.nth(index)).to_be_visible()
        self.course_delete_menu_item.nth(index).click()





