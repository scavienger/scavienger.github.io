
import unittest
import os
import shutil
import json
from scripts.generate_post import PostGenerator

class TestPostGenerator(unittest.TestCase):
    def setUp(self):
        self.test_dir = "_posts/_test_gen"
        if os.path.exists(self.test_dir):
            shutil.rmtree(self.test_dir)
        self.generator = PostGenerator(posts_dir=self.test_dir)

    def tearDown(self):
        if os.path.exists(self.test_dir):
            shutil.rmtree(self.test_dir)

    def test_liquid_syntax_escaping(self):
        """Test Case 1: Verify that code containing {{ and }} is wrapped in {% raw %} tags."""
        data = {
            "title": "Liquid Test",
            "date": "2025-01-01",
            "difficulty": "Easy",
            "content": "Test content",
            "link": "https://leetcode.com/problems/test",
            "question_id": "1",
            "ai_solutions": [
                {
                    "model": "gemini-3-flash-preview",
                    "generated_at": "2025-01-01 12:00:00",
                    "approach": "Test approach",
                    "solutions": {
                        "go": "package main\\nfunc main() {\\n    fmt.Println(\\\"{{}}\\\")\\n}"
                    },
                    "time_complexity": "O(1)",
                    "space_complexity": "O(1)"
                }
            ]
        }
        filepath = self.generator.generate_post(data)
        self.assertTrue(filepath)
        
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        # Check for raw tags around the code
        self.assertIn('{% raw %}', content)
        self.assertIn('{% endraw %}', content)
        # The actual Go code should be present
        self.assertIn('fmt.Println', content)

    def test_partial_model_failure(self):
        """Test Case 2: Verify failed solution still renders correctly."""
        data = {
            "title": "Partial Failure Test",
            "date": "2025-01-02",
            "difficulty": "Medium",
            "content": "Test content",
            "link": "https://leetcode.com/problems/test-2",
            "question_id": "2",
            "ai_solutions": [
                {
                    "model": "gemini-3-flash-preview",
                    "generated_at": "2025-01-02 12:00:00",
                    "approach": "Failed to parse AI response",
                    "solutions": {
                        "python": "# Failed code"
                    },
                    "time_complexity": "N/A",
                    "space_complexity": "N/A"
                }
            ]
        }
        filepath = self.generator.generate_post(data)
        self.assertTrue(filepath)
        
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        # Error message should show
        self.assertIn("Failed to parse AI response", content)

    def test_full_success_indentation(self):
        """Test Case 3: Verify full success and correct indentation."""
        data = {
            "title": "Indentation Test",
            "date": "2025-01-03",
            "difficulty": "Hard",
            "content": "Test content",
            "link": "https://leetcode.com/problems/test-3",
            "question_id": "3",
            "ai_solutions": [
                {
                    "model": "gemini-3-flash-preview",
                    "generated_at": "2025-01-03 12:00:00",
                    "approach": "Approach 1",
                    "solutions": {
                        "python": "    def test():\\n        return True"
                    },
                    "time_complexity": "O(1)",
                    "space_complexity": "O(1)"
                }
            ]
        }
        filepath = self.generator.generate_post(data)
        self.assertTrue(filepath)
        
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        # Check indentation for Gemini (should be dedented)
        self.assertIn("def test():", content)
        self.assertIn("return True", content)
        

    def test_raw_html_rendering(self):
        """Test Case 4: Verify HTML is rendered as-is in Problem Description."""
        html = "<p>We have two special characters:</p>\n<ul>\n<li>First character</li>\n<li>Second character</li>\n</ul>"
        
        data = {
            "title": "HTML Test",
            "date": "2025-01-04",
            "difficulty": "Easy",
            "content": html,
            "link": "https://leetcode.com/problems/html-test",
            "question_id": "4",
            "ai_solutions": []
        }
        
        filepath = self.generator.generate_post(data)
        self.assertTrue(filepath)
        
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        # Check for Problem Description section and preserved HTML
        self.assertIn("## Problem Description", content)
        self.assertIn("<ul>", content)
        self.assertIn("<li>First character</li>", content)
        self.assertIn("<li>Second character</li>", content)

    def test_liquid_escaping_in_description_and_hints(self):
        """Test Case 5: Verify {{ and {% in problem description, hints, and approach are escaped."""
        data = {
            "title": "Brace Expansion II",
            "date": "2026-09-25",
            "difficulty": "Hard",
            "content": '<p>Example: <code>R("{{a,b},{b,c}}") = {"a","b","c"}</code></p>',
            "hints": ["Try parsing {{nested}} braces and {% tags %}."],
            "link": "https://leetcode.com/problems/brace-expansion-ii/",
            "question_id": "1096",
            "ai_solutions": [
                {
                    "model": "gemini-3-flash-preview",
                    "generated_at": "2026-09-25 00:00:00",
                    "approach": "Handle {{a,b}} using recursive descent.",
                    "solutions": {"python": "print('ok')"},
                    "time_complexity": "O(N) for {{expr}}",
                    "space_complexity": "O(N)"
                }
            ]
        }

        filepath = self.generator.generate_post(data)
        self.assertTrue(filepath)

        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        # Verify raw tags escape {{ and {% outside code blocks
        self.assertIn('{% raw %}{{{% endraw %}a,b},{b,c}}', content)
        self.assertIn('{% raw %}{{{% endraw %}nested}}', content)
        self.assertIn('{% raw %}{%{% endraw %} tags %}', content)
        self.assertIn('{% raw %}{{{% endraw %}a,b}}', content)
        self.assertIn('{% raw %}{{{% endraw %}expr}}', content)

    def test_code_tabs_escape_literal_endraw_and_ignore_non_string(self):
        """Test Case 6: Verify literal {% endraw %} in code is safely split and None code values are ignored."""
        data = {
            "title": "Endraw Safety",
            "date": "2026-10-01",
            "difficulty": "Easy",
            "content": "Safe test",
            "link": "https://leetcode.com/problems/endraw-safety/",
            "question_id": "9999",
            "ai_solutions": [
                {
                    "model": "gpt-6-luna",
                    "generated_at": "2026-10-01 00:00:00 UTC",
                    "approach": "Return marker.",
                    "solutions": {
                        "cpp": None,
                        "python": 's = "{% endraw %}"',
                    },
                    "time_complexity": "O(1)",
                    "space_complexity": "O(1)",
                }
            ],
        }

        filepath = self.generator.generate_post(data)
        self.assertTrue(filepath)

        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        self.assertIn('{% endraw %}{{ "{% endraw %}" }}{% raw %}', content)
        self.assertNotIn('id="lang-cpp"', content)
        self.assertIn('id="lang-python" checked', content)

if __name__ == '__main__':
    unittest.main()
