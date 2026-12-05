from typing import Union

from playwright.sync_api import Locator, Page

from framework.ui.constants.elements import ElementType
from framework.ui.elements.base_element import BaseElement

IS_IMAGE_LOADED_SCRIPT = "img => img.complete && img.naturalWidth > 0"


class Image(BaseElement):

    def __init__(self, page: Page, locator: Union[Locator, str], name: str):
        super().__init__(page, locator, name, ElementType.IMAGE)

    def is_broken(self) -> bool:
        """An image is broken when the browser finished loading it but has no pixels to render."""
        return not self.locator.evaluate(IS_IMAGE_LOADED_SCRIPT)
