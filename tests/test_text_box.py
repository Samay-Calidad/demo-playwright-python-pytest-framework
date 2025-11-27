import json
import pytest
from utils.data_generator import DataGenerator
from locators.text_box_locators import TextBoxLocators
import time
def load_test_data():
    with open('data/test_data.json') as f:
        return json.load(f)

def test_submit_text_box_form(text_box_page):
    data = load_test_data()
    
    full_name = DataGenerator.get_random_full_name()
    email = DataGenerator.get_random_email()
    current_address = DataGenerator.get_random_current_address()
    permanent_address = data['permanent_address']

    text_box_page.navigate_to_text_box_page()
    text_box_page.submit_form(full_name, email, current_address, permanent_address)
    # Verification
    # In a real scenario, we would assert the output. 
    # For this demo, we just check if the submit button was clicked and no error occurred.
    assert text_box_page.page.is_visible(TextBoxLocators.OUTPUT_BOX)
    assert text_box_page.page.text_content(TextBoxLocators.OUTPUT_NAME).strip() == f"Name:{full_name}"
    assert text_box_page.page.text_content(TextBoxLocators.OUTPUT_EMAIL).strip() == f"Email:{email}"
    assert text_box_page.page.text_content(TextBoxLocators.OUTPUT_CURRENT_ADDRESS).strip() == f"Current Address :{current_address}"
    assert text_box_page.page.text_content(TextBoxLocators.OUTPUT_PERMANENT_ADDRESS).strip() == f"Permananet Address :{permanent_address}"

@pytest.mark.parametrize("email", [
    "invalid-email",
    "invalid.email",
    "invalid@email",
    "invalid@.com",
    "@example.com",
    "email@example",
    "email@-example.com",
    "email@111.222.333.44444",
    "email@example..com",
    "Abc..123@example.com"
])
def test_submit_text_box_form_invalid_email(text_box_page, email):
    full_name = DataGenerator.get_random_full_name()
    current_address = DataGenerator.get_random_current_address()
    permanent_address = "Permanent Address"

    text_box_page.navigate_to_text_box_page()
    text_box_page.submit_form(full_name, email, current_address, permanent_address)
    
    assert text_box_page.page.is_visible(TextBoxLocators.EMAIL_ERROR)
