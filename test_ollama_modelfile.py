import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ollama_modelfile as m
class T(unittest.TestCase):
    def test_from(self):
        text = m.render("llama3.2", "Be brief.", 0.2)
        self.assertTrue(text.startswith("FROM llama3.2"))
        self.assertIn("Be brief.", text)
    def test_temp(self):
        with self.assertRaises(ValueError):
            m.render("llama3.2", "Be brief.", 1.5)
    def test_newline(self):
        with self.assertRaises(ValueError):
            m.render("llama3.2", "line\nbreak", 0.2)
