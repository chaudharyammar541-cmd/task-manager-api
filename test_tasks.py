import unittest

import tasks


class TestTasks(unittest.TestCase):
    def setUp(self):
        tasks.tasks.clear()

    def test_add_and_list(self):
        tasks.add_task("Learn Python", 1)
        self.assertEqual(len(tasks.list_tasks()), 1)
        self.assertEqual(tasks.list_tasks()[0]["status"], "pending")

    def test_find(self):
        tasks.add_task("Learn Python", 1)
        self.assertEqual(tasks.find_task(1)["title"], "Learn Python")
        self.assertIsNone(tasks.find_task(99))

    def test_complete_and_filter(self):
        tasks.add_task("Learn Python", 1)
        tasks.add_task("Build project", 2)
        self.assertTrue(tasks.complete_task(1))
        self.assertFalse(tasks.complete_task(99))
        self.assertEqual(len(tasks.filter_tasks("completed")), 1)
        self.assertEqual(len(tasks.filter_tasks("pending")), 1)

    def test_update(self):
        tasks.add_task("Learn Python", 1)
        self.assertTrue(tasks.update_task(1, "Learn Python functions"))
        self.assertFalse(tasks.update_task(99, "Nobody"))
        self.assertEqual(tasks.find_task(1)["title"], "Learn Python functions")

    def test_delete(self):
        tasks.add_task("Learn Python", 1)
        self.assertTrue(tasks.delete_task(1))
        self.assertFalse(tasks.delete_task(1))
        self.assertEqual(tasks.list_tasks(), [])


if __name__ == "__main__":
    unittest.main()
