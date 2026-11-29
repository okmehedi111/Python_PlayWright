from playwright.sync_api import Page
from framework.ui.elements.label import Label
from framework.ui.elements.frame import Frame
from framework.ui.pages.base_page import BasePage


class NestedFramesPage(BasePage):
    def __init__(self, page: Page):

        self._top_frame = Frame(
            page,
            page.locator('frame[name="frame-top"]'),
            "Top Frame"
        )

        super().__init__(page, self._top_frame, "Nested Frames Page")

        top_frame_content = self._top_frame.locator.content_frame

        self._left_frame_body = Label(
            page,
            top_frame_content.frame_locator('frame[name="frame-left"]').locator("body"),
            "Left Frame Body"
        )

        self._right_frame_body = Label(
            page,
            top_frame_content.frame_locator('frame[name="frame-right"]').locator("body"),
            "Right Frame Body"
        )

    def get_left_frame_text(self) -> str:
        return self._left_frame_body.get_text()

    def get_right_frame_text(self) -> str:
        return self._right_frame_body.get_text()