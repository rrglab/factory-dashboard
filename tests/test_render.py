import json
from pathlib import Path
import unittest
from jsonschema import ValidationError
from render import render

class TestRender(unittest.TestCase):
    def setUp(self):
        self.data=json.loads((Path(__file__).resolve().parents[1]/"examples/registry.json").read_text())
    def test_render(self):
        s=render(self.data)
        self.assertIn("Example build factory",s)
        self.assertIn("Declared registry snapshot",s)
        self.assertIn("example/verify",s)
    def test_escape(self):
        self.data["factories"][0]["name"]="<script>alert(1)</script>"
        s=render(self.data)
        self.assertNotIn("<script>",s)
        self.assertIn("&lt;script&gt;",s)
    def test_duplicate(self):
        self.data["factories"].append(self.data["factories"][0])
        with self.assertRaises(ValueError): render(self.data)
    def test_unknown_dependency(self):
        self.data["factories"][0]["depends_on"]=["unknown"]
        with self.assertRaises(ValueError): render(self.data)
    def test_invalid_state(self):
        self.data["factories"][0]["state"]="verified"
        with self.assertRaises(ValidationError): render(self.data)
    def test_deterministic(self):
        self.assertEqual(render(self.data),render(self.data))
