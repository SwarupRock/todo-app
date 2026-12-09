import unittest
from todo import TodoList, format_task_count


class TestTodoList(unittest.TestCase):
    def test_add_task(self):
        todo = TodoList()
        todo.add("Buy milk")
        self.assertEqual(todo.tasks, ["Buy milk"])

    def test_list_tasks(self):
        todo = TodoList()
        todo.add("Buy milk")
        todo.add("Write unit tests")
        self.assertEqual(todo.list_tasks(), ["Buy milk", "Write unit tests"])

    def test_mark_task_completed(self):
        todo = TodoList()
        todo.add("Buy milk")
        todo.complete("Buy milk")
        self.assertTrue(todo.is_completed("Buy milk"))

    def test_add_task_with_priority(self):
        todo = TodoList()
        todo.add("Buy milk")
        todo.add("Submit SEAM Lab", priority="High")
        self.assertEqual(todo.get_priority("Buy milk"), "Medium")
        self.assertEqual(todo.get_priority("Submit SEAM Lab"), "High")
        self.assertEqual(format_task_count(todo), "To-Do items (2)")


if __name__ == "__main__":
    unittest.main()
