import pytest
from playwright.sync_api import sync_playwright
from config.config import Config
from pages.text_box_page import TextBoxPage

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "viewport": {
            "width": 1920,
            "height": 1080,
        }
    }

@pytest.fixture(scope="function")
def page_obj(page):
    page.goto(Config.BASE_URL)
    return page

@pytest.fixture(scope="function")
def text_box_page(page_obj):
    return TextBoxPage(page_obj)

@pytest.fixture(scope="function")
def ozar_login_page(page):
    from pages.ozar_login_page import OzarLoginPage
    return OzarLoginPage(page)

@pytest.fixture(scope="function")
def task_management_page(page):
    from pages.task_management_page import TaskManagementPage
    return TaskManagementPage(page)

def pytest_sessionfinish(session, exitstatus):
    from utils.report_manager import ReportManager
    from utils.email_sender import EmailSender
    import os

    # Generate Report
    report_manager = ReportManager(report_path='.report.json', template_dir='utils', output_dir='.')
    try:
        html_content = report_manager.generate_report()
        print("\nEmail report generated successfully.")
    except Exception as e:
        print(f"\nFailed to generate email report: {e}")
        return

    # Send Email
    email_sender = EmailSender(
        smtp_server=os.getenv("SMTP_SERVER"),
        smtp_port=os.getenv("SMTP_PORT"),
        sender_email=os.getenv("SENDER_EMAIL"),
        sender_password=os.getenv("SENDER_PASSWORD")
    )
    
    email_sender.send_email(
        recipient_email="samay.thakkar@calidadinfotech.com",
        subject="Test Execution Report",
        html_body=html_content,
        image_path="summary_chart.png",
        attachments=[".report.json", "report.html"]
    )
