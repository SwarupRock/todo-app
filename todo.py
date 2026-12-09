class TodoList:
    """In-memory To-Do List manager."""

    def __init__(self):
        self.tasks = []
        self.completed = set()

    def add(self, title):
        """Add a non-empty task title to the list."""
        cleaned = title.strip()
        if not cleaned:
            raise ValueError("Task title cannot be empty")
        self.tasks.append(cleaned)

    def list_tasks(self):
        """Return a shallow copy of saved tasks."""
        return list(self.tasks)

    def complete(self, title):
        """Mark an existing task as completed."""
        if title not in self.tasks:
            raise ValueError(f"Task not found: {title}")
        self.completed.add(title)

    def is_completed(self, title):
        """Return True if the given task is completed."""
        return title in self.completed
