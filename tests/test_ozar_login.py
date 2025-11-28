import pytest
from pages.ozar_login_page import OzarLoginPage
from locators.ozar_login_locators import OzarLoginLocators

def test_ozar_login(ozar_login_page):
    email = "pratik102@hotmail.com"
    password = "test1234*"
    
    ozar_login_page.navigate_to_login_page()
    ozar_login_page.login(email, password)
    
    # Wait for navigation or success indicator
    # Add appropriate assertion based on expected behavior after login
    ozar_login_page.page.wait_for_timeout(2000)
