import re
from pages.login_page import LoginPage
from playwright.sync_api import Page, expect  # type: ignore[import-not-found]

class ForgotPassword(LoginPage):    
    def __init__(self, page: Page) -> None:
            super().__init__(page)   

    def verify_rest_password_header(self) -> None:
        expect(self.page.get_by_text("Reset Password", exact=True)).to_be_visible()

    def fill_username(self, username: str) -> None:
        self.page.get_by_role("textbox", name="Username").fill("Admin")       
   
    def cancel_reset(self) -> Page:
            self.page.get_by_role("button", name="Cancel").click()
            expect(self.page.locator("//h5[normalize-space()='Login']")).to_have_text("Login")

    def reset_password_after_header(self) -> Page:
                popupheader=self.page.locator("//h6[normalize-space()='Reset password link was not sent']")
                self.page.get_by_role("textbox", name="Username").fill("Admin")
                self.page.get_by_role("button", name="Reset Password")
                expect(self.popupheader).to_have_text("Reset password link was not sent")
                


                  


