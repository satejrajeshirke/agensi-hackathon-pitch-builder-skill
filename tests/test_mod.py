import unittest
from scripts.mod import build_pitch
class T(unittest.TestCase):
    def test_p(self): self.assertIn("->", build_pitch("App", "Slow", "Fast"))
