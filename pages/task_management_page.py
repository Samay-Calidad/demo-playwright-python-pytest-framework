from pages.base_page import BasePage
from locators.task_management_locators import TaskManagementLocators

class TaskManagementPage(BasePage):
    """
    Page Object for Task Management Tool - Create Task functionality
    TODO: Update base URL once the application is deployed
    """
    
    def __init__(self, page):
        super().__init__(page)
        self.base_url = "https://your-task-management-app.com"  # TODO: Update with actual URL
    
    def navigate_to_task_management(self):
        """Navigate to the Task Management Tool"""
        self.navigate(self.base_url)
    
    def click_create_task_button(self):
        """Click the Create Task button to open the form"""
        self.click(TaskManagementLocators.CREATE_TASK_BUTTON)
    
    def fill_task_form(self, task_name, description=None, priority=None, due_date=None, assignee=None, status=None):
        """
        Fill the create task form with provided data
        
        Args:
            task_name (str): Required - Name of the task
            description (str): Optional - Task description
            priority (str): Optional - Task priority (e.g., 'High', 'Medium', 'Low')
            due_date (str): Optional - Due date in format YYYY-MM-DD
            assignee (str): Optional - Assignee name or ID
            status (str): Optional - Task status (e.g., 'To Do', 'In Progress', 'Done')
        """
        self.fill(TaskManagementLocators.TASK_NAME_INPUT, task_name)
        
        if description:
            self.fill(TaskManagementLocators.TASK_DESCRIPTION_INPUT, description)
        
        if priority:
            self.click(TaskManagementLocators.TASK_PRIORITY_DROPDOWN)
            self.click(f"text={priority}")  # TODO: Update based on actual dropdown implementation
        
        if due_date:
            self.fill(TaskManagementLocators.TASK_DUE_DATE_INPUT, due_date)
        
        if assignee:
            self.click(TaskManagementLocators.TASK_ASSIGNEE_DROPDOWN)
            self.click(f"text={assignee}")  # TODO: Update based on actual dropdown implementation
        
        if status:
            self.click(TaskManagementLocators.TASK_STATUS_DROPDOWN)
            self.click(f"text={status}")  # TODO: Update based on actual dropdown implementation
    
    def submit_task(self):
        """Click the Submit button to create the task"""
        self.click(TaskManagementLocators.SUBMIT_BUTTON)
    
    def cancel_task_creation(self):
        """Click the Cancel button to abort task creation"""
        self.click(TaskManagementLocators.CANCEL_BUTTON)
    
    def create_task(self, task_name, description=None, priority=None, due_date=None, assignee=None, status=None):
        """
        Complete flow to create a new task
        
        Args:
            task_name (str): Required - Name of the task
            description (str): Optional - Task description
            priority (str): Optional - Task priority
            due_date (str): Optional - Due date
            assignee (str): Optional - Assignee
            status (str): Optional - Task status
        """
        self.click_create_task_button()
        self.fill_task_form(task_name, description, priority, due_date, assignee, status)
        self.submit_task()
    
    def get_success_message(self):
        """Get the success message text after creating a task"""
        return self.get_text(TaskManagementLocators.SUCCESS_MESSAGE)
    
    def get_error_message(self):
        """Get the error message text if task creation fails"""
        return self.get_text(TaskManagementLocators.ERROR_MESSAGE)
    
    def is_task_created(self, task_name):
        """
        Verify if a task with the given name exists in the task list
        
        Args:
            task_name (str): Name of the task to verify
            
        Returns:
            bool: True if task exists, False otherwise
        """
        # TODO: Update implementation based on actual task list structure
        return self.page.is_visible(f"text={task_name}")
