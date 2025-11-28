import pytest
from pages.task_management_page import TaskManagementPage
from locators.task_management_locators import TaskManagementLocators
from utils.data_generator import DataGenerator
from datetime import datetime, timedelta

"""
Test Suite for TMT-1: Create a New Task
JIRA Ticket: https://calidadinfotech.atlassian.net/browse/TMT-1

TODO: Update these tests once the Task Management Tool is deployed
- Update locators in task_management_locators.py
- Update base URL in task_management_page.py
- Update assertions based on actual application behavior
- Add/remove test cases based on actual requirements
"""

@pytest.fixture(scope="function")
def task_management_page(page):
    return TaskManagementPage(page)


class TestCreateTask:
    """Test cases for creating a new task"""
    
    def test_create_task_with_required_fields_only(self, task_management_page):
        """
        Test Case: Create a task with only required fields
        Expected: Task should be created successfully
        """
        task_name = f"Test Task {DataGenerator.get_random_full_name()}"
        
        task_management_page.navigate_to_task_management()
        task_management_page.create_task(task_name=task_name)
        
        # TODO: Update assertion based on actual success behavior
        assert task_management_page.is_task_created(task_name)
        # OR
        # assert "Task created successfully" in task_management_page.get_success_message()
    
    def test_create_task_with_all_fields(self, task_management_page):
        """
        Test Case: Create a task with all fields populated
        Expected: Task should be created successfully with all details
        """
        task_name = f"Complete Task {DataGenerator.get_random_full_name()}"
        description = "This is a test task with all fields populated"
        priority = "High"
        due_date = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")
        assignee = "Test User"  # TODO: Update with actual user
        status = "To Do"
        
        task_management_page.navigate_to_task_management()
        task_management_page.create_task(
            task_name=task_name,
            description=description,
            priority=priority,
            due_date=due_date,
            assignee=assignee,
            status=status
        )
        
        # TODO: Update assertion
        assert task_management_page.is_task_created(task_name)
    
    def test_create_task_without_required_fields(self, task_management_page):
        """
        Test Case: Attempt to create a task without required fields
        Expected: Should show validation error
        """
        task_management_page.navigate_to_task_management()
        task_management_page.click_create_task_button()
        task_management_page.submit_task()
        
        # TODO: Update assertion based on actual validation behavior
        assert task_management_page.page.is_visible(TaskManagementLocators.REQUIRED_FIELD_ERROR)
        # OR
        # assert "Task name is required" in task_management_page.get_error_message()
    
    @pytest.mark.parametrize("task_name", [
        "",  # Empty name
        " ",  # Whitespace only
        "a" * 256,  # Exceeds max length (assuming 255 char limit)
    ])
    def test_create_task_with_invalid_task_name(self, task_management_page, task_name):
        """
        Test Case: Attempt to create a task with invalid task name
        Expected: Should show validation error
        """
        task_management_page.navigate_to_task_management()
        task_management_page.click_create_task_button()
        task_management_page.fill_task_form(task_name=task_name)
        task_management_page.submit_task()
        
        # TODO: Update assertion based on actual validation
        assert task_management_page.page.is_visible(TaskManagementLocators.ERROR_MESSAGE)
    
    def test_create_task_with_past_due_date(self, task_management_page):
        """
        Test Case: Create a task with a past due date
        Expected: Should either show warning or allow creation (depends on requirements)
        """
        task_name = f"Past Due Task {DataGenerator.get_random_full_name()}"
        past_date = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
        
        task_management_page.navigate_to_task_management()
        task_management_page.create_task(
            task_name=task_name,
            due_date=past_date
        )
        
        # TODO: Update based on actual requirement
        # Option 1: Should show warning but allow creation
        # Option 2: Should prevent creation
        pass
    
    def test_cancel_task_creation(self, task_management_page):
        """
        Test Case: Start creating a task but cancel
        Expected: Task should not be created, form should close
        """
        task_name = f"Cancelled Task {DataGenerator.get_random_full_name()}"
        
        task_management_page.navigate_to_task_management()
        task_management_page.click_create_task_button()
        task_management_page.fill_task_form(task_name=task_name)
        task_management_page.cancel_task_creation()
        
        # TODO: Update assertion
        assert not task_management_page.is_task_created(task_name)
    
    def test_create_multiple_tasks_with_same_name(self, task_management_page):
        """
        Test Case: Create multiple tasks with the same name
        Expected: Should either allow or prevent based on requirements
        """
        task_name = "Duplicate Task Name"
        
        task_management_page.navigate_to_task_management()
        
        # Create first task
        task_management_page.create_task(task_name=task_name)
        
        # Attempt to create second task with same name
        task_management_page.create_task(task_name=task_name)
        
        # TODO: Update based on actual requirement
        # Option 1: Should allow duplicates
        # Option 2: Should show error for duplicate names
        pass
    
    @pytest.mark.parametrize("priority", ["Low", "Medium", "High", "Critical"])
    def test_create_task_with_different_priorities(self, task_management_page, priority):
        """
        Test Case: Create tasks with different priority levels
        Expected: Task should be created with the selected priority
        """
        task_name = f"{priority} Priority Task {DataGenerator.get_random_full_name()}"
        
        task_management_page.navigate_to_task_management()
        task_management_page.create_task(
            task_name=task_name,
            priority=priority
        )
        
        # TODO: Update assertion to verify priority was set correctly
        assert task_management_page.is_task_created(task_name)
