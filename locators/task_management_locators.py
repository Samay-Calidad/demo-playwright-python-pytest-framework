class TaskManagementLocators:
    # Navigation
    CREATE_TASK_BUTTON = "button:has-text('Create Task')"  # TODO: Update with actual locator
    
    # Create Task Form Fields
    TASK_NAME_INPUT = "#taskName"  # TODO: Update with actual locator
    TASK_DESCRIPTION_INPUT = "#taskDescription"  # TODO: Update with actual locator
    TASK_PRIORITY_DROPDOWN = "#taskPriority"  # TODO: Update with actual locator
    TASK_DUE_DATE_INPUT = "#taskDueDate"  # TODO: Update with actual locator
    TASK_ASSIGNEE_DROPDOWN = "#taskAssignee"  # TODO: Update with actual locator
    TASK_STATUS_DROPDOWN = "#taskStatus"  # TODO: Update with actual locator
    
    # Form Actions
    SUBMIT_BUTTON = "button[type='submit']"  # TODO: Update with actual locator
    CANCEL_BUTTON = "button:has-text('Cancel')"  # TODO: Update with actual locator
    
    # Validation & Messages
    SUCCESS_MESSAGE = ".success-message"  # TODO: Update with actual locator
    ERROR_MESSAGE = ".error-message"  # TODO: Update with actual locator
    REQUIRED_FIELD_ERROR = ".field-error"  # TODO: Update with actual locator
    
    # Task List/View
    TASK_LIST_CONTAINER = ".task-list"  # TODO: Update with actual locator
    TASK_ITEM = ".task-item"  # TODO: Update with actual locator
