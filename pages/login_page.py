
class LoginPage:

    def __init__(self, page):
        self.page = page

        # Locators
        self.username = page.locator("#user-name")
        self.password = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.error_message = page.locator("[data-test='error']")

    # Open the application
    def open_login_page(self):
        self.page.goto("https://www.saucedemo.com")

    # Enter username and password
    def enter_credentials(self, username, password):
        self.username.fill(username)
        self.password.fill(password)

    # Click login button
    def click_login(self):
        self.login_button.click()

    # Get error message
    def get_error_message(self):
        return self.error_message.inner_text()
