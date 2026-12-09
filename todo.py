class TodoList:
    """In-memory To-Do List manager."""

    VALID_PRIORITIES = ("High", "Medium", "Low")

    def __init__(self):
        self.tasks = []
        self.completed = set()
        self.priorities = {}

    @staticmethod
    def _normalize_title(title):
        cleaned = title.strip()
        if not cleaned:
            raise ValueError("Task title cannot be empty")
        return cleaned

    def add(self, title, priority="Medium"):
        """Add a non-empty task title with an optional priority."""
        if priority not in self.VALID_PRIORITIES:
            raise ValueError(f"Invalid priority: {priority}")
        normalized = self._normalize_title(title)
        self.tasks.append(normalized)
        self.priorities[normalized] = priority

    def get_priority(self, title):
        """Return the priority assigned to the given task."""
        normalized = self._normalize_title(title)
        if normalized not in self.priorities:
            raise ValueError(f"Task not found: {normalized}")
        return self.priorities[normalized]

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
    return f"To-Do items ({len(todo.list_tasks())})"
