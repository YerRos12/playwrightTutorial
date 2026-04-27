from playwright.sync_api import Playwright, expect

#My Variables
URL = "https://symonstorozhenko.wixsite.com/website-1"
EMAIL = "gabey12@hotmaill.com"
PASSWORD = "test123456"


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False, slow_mo=500)
    context = browser.new_context()
    page = context.new_page()

    page.goto(URL)
    page.wait_for_load_state("networkidle")

    profile_button = page.get_by_test_id("handle-button")
    switch_to_signup_button = page.get_by_test_id("signUp.switchToSignUp")
    login_with_email_button = page.get_by_role("button", name="Log in with Email")

    email_input = page.get_by_test_id("emailAuth").get_by_role("textbox", name="Email")
    password_input = page.get_by_role("textbox", name="Password")
    submit_button = page.get_by_test_id("submit").get_by_test_id("buttonElement")

    welcome_message = page.get_by_text("Welcome")

    profile_button.click()
    switch_to_signup_button.click()
    login_with_email_button.click()

    page.wait_for_timeout(1000)

    email_input.click()
    email_input.fill(EMAIL)

    password_input.click()
    password_input.fill(PASSWORD)

    submit_button.click()

    expect(welcome_message).to_be_visible(timeout=10000)

    print("Good job")

    context.close()
    browser.close()