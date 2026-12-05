from playwright.sync_api import Page

from framework.ui.decorators.decorators import step
from framework.ui.elements.elements_list import ElementsList
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage

AVATAR_LOCATOR = "img[alt='User Avatar']"
CAPTION_LOCATOR = "h5"
PROFILE_LINK_LOCATOR = "a[href*='/users/']"
HEADING_TEXT = "Hovers"


class HoversPage(BasePage):
    def __init__(self, page: Page):
        unique_element = Label(page, page.get_by_role("heading", name=HEADING_TEXT), "Hovers Page Header")
        super().__init__(page, unique_element, "Hovers Page")
        self._avatars = ElementsList(page, AVATAR_LOCATOR, "Avatars", Label)
        self._captions = ElementsList(page, CAPTION_LOCATOR, "Captions", Label)
        self._profile_links = ElementsList(page, PROFILE_LINK_LOCATOR, "Profile links", Label)

    @staticmethod
    def _get_by_number(elements: ElementsList, number: int) -> Label:
        """Returns the element by its human-friendly number (starting from 1)."""
        return elements.get_list_of_elements()[number - 1]

    @step("Hover over avatar {number}")
    def hover_avatar(self, number: int) -> None:
        self._get_by_number(self._avatars, number).move_to()

    def is_caption_displayed(self, number: int) -> bool:
        caption = self._get_by_number(self._captions, number)
        profile_link = self._get_by_number(self._profile_links, number)
        return caption.state.is_displayed() and profile_link.state.is_displayed()

    def get_caption_text(self, number: int) -> str:
        return self._get_by_number(self._captions, number).get_text()

    def get_profile_link_text(self, number: int) -> str:
        return self._get_by_number(self._profile_links, number).get_text()
