class TodoList:
    """In-memory To-Do List manager."""

    def __init__(self):
        self.tasks = []

    def add(self, title):
        """Add a non-empty task title to the list."""
        cleaned = title.strip()
        if not cleaned:
            raise ValueError("Task title cannot be empty")
        self.tasks.append(cleaned)

    def list_tasks(self):
        """Return a shallow copy of saved tasks."""
        return list(self.tasks)
