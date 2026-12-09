from behave import given, when, then
from configs.settings import Test_APP_URL2
from playwright.sync_api import expect
from framework.utils.string_utils import generate_random_string

@given('UI Test Automation Playground page is open')
def test_automation_playground_page(context):
    context.browser.page.goto(Test_APP_URL2)
    header = context.browser.page.locator("#title")
    expect(header).to_contain_text("UI Test Automation")

@when('the user click on "{link_name}" link')
def test_link_click(context, link_name):
    context.browser.page.get_by_role("link", name=link_name).click()

@then('the "{page_header}" page is opens')
def test_login_page(context, page_header):
    header = context.browser.page.locator(".container h3")
    expect(header).to_contain_text(page_header)

@when('the user enter a random user name')
def test_user_enter_random_user(context):
    context.username = generate_random_string(7)
    context.browser.page.locator("input[name='UserName']").fill(context.username)

@when('the user enter password "{password}"')
def test_user_enter_password(context, password):
    context.browser.page.locator("input[name='Password']").fill(password)

@when('the user click on "{button_name}" button')
def test_login_button(context, button_name):
    context.browser.page.get_by_role("button", name=button_name).click()

@then('the Welcome message with the user name is displayed')
def test_welcome_message(context):
    message = context.browser.page.locator("#loginstatus")
    expect(message).to_contain_text(f"Welcome, {context.username}!")



