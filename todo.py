class TodoList:
    """In-memory To-Do List manager."""

    def __init__(self):
        self.tasks = []
        self.completed = set()

    @staticmethod
    def _normalize_title(title):
        cleaned = title.strip()
        if not cleaned:
            raise ValueError("Task title cannot be empty")
        return cleaned

    def add(self, title):
        """Add a non-empty task title to the list."""
        self.tasks.append(self._normalize_title(title))

    def list_tasks(self):
        """Return a shallow copy of saved tasks."""
        return list(self.tasks)

    def complete(self, title):
        """Mark an existing task as completed."""
        normalized = self._normalize_title(title)
        if normalized not in self.tasks:
            raise ValueError(f"Task not found: {normalized}")
        self.completed.add(normalized)

    def is_completed(self, title):
        """Return True if the given task is completed."""
        return self._normalize_title(title) in self.completed

def format_task_count(todo):
    return f"Active To-Do items: {len(todo.list_tasks())}"
