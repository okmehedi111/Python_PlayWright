import logging
from typing import List

from playwright.sync_api import Page

from framework.ui.elements.elements_list import ElementsList
from framework.ui.elements.image import Image
from framework.ui.elements.label import Label
from framework.ui.pages.base_page import BasePage

logger = logging.getLogger(__name__)

IMAGES_LOCATOR = "#content img"
SOURCE_ATTRIBUTE = "src"
HEADING_TEXT = "Broken Images"


class BrokenImagesPage(BasePage):
    def __init__(self, page: Page):
        unique_element = Label(page, page.get_by_role("heading", name=HEADING_TEXT), "Broken Images Page Header")
        super().__init__(page, unique_element, "Broken Images Page")
        self._images = ElementsList(page, IMAGES_LOCATOR, "Images", Image)

    def get_images_count(self) -> int:
        return self._images.count()

    def get_broken_image_sources(self) -> List[str]:
        images = self._images.get_list_of_elements()
        broken_sources = [image.get_attribute(SOURCE_ATTRIBUTE) for image in images if image.is_broken()]
        logger.info(f"Broken images ({len(broken_sources)} of {len(images)}): {broken_sources}")
        return broken_sources
