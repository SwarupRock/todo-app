import unittest
from todo import TodoList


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


if __name__ == "__main__":
    unittest.main()
