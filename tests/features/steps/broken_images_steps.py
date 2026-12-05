from behave import then

from pages.broken_images_page import BrokenImagesPage


@then("the page has {expected_total:d} images, {expected_broken:d} of them broken and {expected_valid:d} valid")
def step_verify_images(context, expected_total, expected_broken, expected_valid):
    broken_images_page: BrokenImagesPage = context.page_factory.get_page(BrokenImagesPage)
    broken_images_page.wait_for_page_to_load()
    actual_total = broken_images_page.get_images_count()
    actual_broken = len(broken_images_page.get_broken_image_sources())
    actual_valid = actual_total - actual_broken
    assert (actual_total, actual_broken, actual_valid) == (expected_total, expected_broken, expected_valid), (
        f"Expected images (total, broken, valid): {(expected_total, expected_broken, expected_valid)}, "
        f"Actual: {(actual_total, actual_broken, actual_valid)}"
    )
