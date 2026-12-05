from playwright.sync_api import Page

from framework.ui.elements.frame import Frame
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage

TOP_FRAME_LOCATOR = 'frame[name="frame-top"]'
MIDDLE_FRAME_LOCATOR = 'frame[name="frame-middle"]'
BOTTOM_FRAME_LOCATOR = 'frame[name="frame-bottom"]'
BODY_LOCATOR = "body"


class NestedFramesPage(BasePage):
    def __init__(self, page: Page):
        top_frame = Frame(page, TOP_FRAME_LOCATOR, "Top Frame")
        super().__init__(page, top_frame, "Nested Frames Page")

        middle_frame = page.frame_locator(TOP_FRAME_LOCATOR).frame_locator(MIDDLE_FRAME_LOCATOR)
        self._middle_frame_body = Label(page, middle_frame.locator(BODY_LOCATOR), "Middle Frame Body")

        bottom_frame = page.frame_locator(BOTTOM_FRAME_LOCATOR)
        self._bottom_frame_body = Label(page, bottom_frame.locator(BODY_LOCATOR), "Bottom Frame Body")

    def get_middle_frame_text(self) -> str:
        return self._middle_frame_body.get_text()

    def get_bottom_frame_text(self) -> str:
        return self._bottom_frame_body.get_text()
