import unittest
from tools.create_item import create_new_item
from tools.git_advanced import git_cmd

class TestTools(unittest.TestCase):
    def test_file_creation(self):
        res = create_new_item("file", {"project_root": "."}, item_kind="python")
        self.assertTrue(res.startswith("✅ Created file:"))
        
    def test_git_security(self):
        res = git_cmd("git rm -rf /")
        self.assertTrue("❌ Blocked git command" in res)