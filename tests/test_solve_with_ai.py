import unittest
from unittest.mock import MagicMock, patch
import sys
import os
import json

# Add scripts directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'scripts'))

from solve_with_ai import AISolutionGenerator

class TestAISolutionGenerator(unittest.TestCase):
    def setUp(self):
        self.generator = AISolutionGenerator()
        self.generator.batch_delay = 0.0
        self.sample_problem = {
            "title": "Two Sum",
            "content": "Find two numbers that add up to target.",
            "difficulty": "Easy",
            "hints": ["Use a hash map"],
            "code_template": "class Solution:\n    def twoSum(self, nums: List[int], target: int) -> List[int]:\n        pass"
        }

    def test_create_prompt(self):
        prompt = self.generator.create_prompt(self.sample_problem, ["Python"])
        self.assertIn("Two Sum", prompt)
        self.assertIn("Easy", prompt)
        self.assertIn("Use a hash map", prompt)
        self.assertIn("class Solution", prompt)
        self.assertIn("Format as JSON", prompt)

    def test_create_prompt_solutions_only_with_reference(self):
        ref_sol = {
            "approach": "Use a hash table to store seen complements in O(n).",
            "solutions": {"python3": "class Solution:\n    def twoSum(self, nums, target):\n        return [0, 1]"},
        }
        prompt = self.generator.create_prompt(
            self.sample_problem,
            ["Rust", "Elixir"],
            include_metadata=False,
            reference_solution=ref_sol,
        )
        self.assertIn("VERIFIED ALGORITHM", prompt)
        self.assertIn("Use a hash table to store seen complements in O(n).", prompt)
        self.assertIn("REFERENCE IMPLEMENTATION (python3):", prompt)
        self.assertNotIn("Code Template (Python):", prompt)

    def test_detect_indent_unit(self):
        code_4_spaces = "def foo():\n    print('bar')"
        self.assertEqual(self.generator._detect_indent_unit(code_4_spaces), 4)
        
        code_2_spaces = "function foo() {\n  console.log('bar');\n}"
        self.assertEqual(self.generator._detect_indent_unit(code_2_spaces), 2)
        
        code_mixed = "def foo():\n  print('bar')" # 2 spaces
        self.assertEqual(self.generator._detect_indent_unit(code_mixed), 2)

    @patch.object(AISolutionGenerator, '_load_snippet')
    def test_clean_code_with_snippet_match(self, mock_load_snippet):
        # Case: Java with 9 spaces excess (Groq bug), Template has 4 spaces
        template = "class Solution {\n    public int countUnguarded(int m, int n) {\n        \n    }\n}"
        mock_load_snippet.return_value = template
        
        # AI output has 9 spaces indent for method body (4 original + 5 extra? No, usually 4 + 7 = 11 or 0 + 9 = 9)
        # Let's simulate the Java case: 
        # Template: 4 spaces
        # AI: 13 spaces (4 + 9)
        ai_code = "class Solution {\n             public int countUnguarded(int m, int n) {\n                 int count = 0;\n             }\n}"
        
        cleaned = self.generator._clean_code(ai_code, "problem-slug", "java")
        
        # Expectation: Excess 9 removed. 13 - 9 = 4 spaces.
        expected = "class Solution {\n    public int countUnguarded(int m, int n) {\n        int count = 0;\n    }\n}"
        self.assertEqual(cleaned.strip(), expected.strip())

    @patch.object(AISolutionGenerator, '_load_snippet')
    def test_clean_code_fallback_indent_unit(self, mock_load_snippet):
        # Case: JS with 11 spaces excess (Groq bug), Template has 0 spaces for function line
        # Template
        template = "var countUnguarded = function(m, n, guards, walls) {\n    \n};"
        mock_load_snippet.return_value = template
        
        # AI output: First line 0 indent, second line 11 indent (4 original + 7 bug)
        ai_code = "var countUnguarded = function(m, n, guards, walls) {\n           let grid = [];\n           return 0;\n       };"
        
        cleaned = self.generator._clean_code(ai_code, "problem-slug", "javascript")
        
        # Expectation: 
        # Snippet match fails for 2nd line (not in template).
        # Fallback logic sees 11 spaces excess.
        # Indent unit detected as 4 (from template).
        # 11 - 4 = 7 (valid bug range).
        # Removes 7 spaces. Result: 4 spaces.
        expected = "var countUnguarded = function(m, n, guards, walls) {\n    let grid = [];\n    return 0;\n};"
        self.assertEqual(cleaned.strip(), expected.strip())

    def test_clean_code_basic(self):
        raw_code = "```python\nprint('hello')\n```"
        cleaned = self.generator._clean_code(raw_code)
        self.assertEqual(cleaned, "print('hello')")

        raw_code_indented = "    print('hello')"
        cleaned = self.generator._clean_code(raw_code_indented)
        self.assertEqual(cleaned, "print('hello')")

    def test_parse_json_response_valid(self):
        json_response = """
        Here is the solution:
        ```json
        {
            "approach": "Hash Map",
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "solutions": {
                "python": "print('hello')"
            }
        }
        ```
        """
        parsed = self.generator.parse_json_response(json_response)
        self.assertEqual(parsed["approach"], "Hash Map")
        self.assertEqual(parsed["solutions"]["python"], "print('hello')")

    def test_parse_json_response_fallback(self):
        # Missing code blocks but valid JSON
        json_response = """
        {
            "approach": "Hash Map",
            "solutions": {
                "python": "print('hello')"
            }
        }
        """
        parsed = self.generator.parse_json_response(json_response)
        self.assertEqual(parsed["approach"], "Hash Map")

    def test_merge_solutions(self):
        base = {"solutions": {"python": "old"}}
        new = {
            "approach": "Better Approach",
            "solutions": {"cpp": "new cpp"}
        }
        self.generator._merge_solutions(base, new)
        self.assertEqual(base["approach"], "Better Approach")
        self.assertEqual(base["solutions"]["python"], "old")
        self.assertEqual(base["solutions"]["cpp"], "new cpp")

    @patch.object(AISolutionGenerator, "_generate_content")
    def test_solve_with_gemini_mock(self, mock_generate):
        # Setup Mock
        mock_response = MagicMock()
        mock_response.candidates = [MagicMock()]
        mock_response.candidates[0].finish_reason = 1
        mock_response.text = json.dumps({
            "approach": "Mock Approach",
            "solutions": {"python": "print('mock')"}
        })
        # Mock usage metadata
        mock_usage = MagicMock()
        mock_usage.prompt_token_count = 10
        mock_usage.candidates_token_count = 20
        mock_usage.total_token_count = 30
        mock_response.usage_metadata = mock_usage

        mock_generate.return_value = mock_response

        self.generator.import_error = None
        self.generator.client = MagicMock()

        result = self.generator.solve_with_gemini(self.sample_problem)

        self.assertIsNotNone(result)
        self.assertIn("solutions", result)
        self.assertIn("python", result["solutions"])
        self.assertIn("elapsed_time", result)
        self.assertGreaterEqual(result["elapsed_time"], 0.0)

    @patch.object(AISolutionGenerator, "_generate_content")
    def test_fallback_on_429_rate_limit(self, mock_generate):
        mock_response = MagicMock()
        mock_response.text = json.dumps({"solutions": {"python": "print('ok')"}})
        mock_generate.side_effect = [
            RuntimeError("429 RESOURCE_EXHAUSTED: Rate limit exceeded for gemini-3.8-flash"),
            mock_response,
        ]
        self.generator.import_error = None
        self.generator.client = MagicMock()
        self.generator.model_name = "gemini-3.8-flash"

        res = self.generator._generate_with_backoff("test prompt", 1)
        self.assertEqual(res, mock_response)
        self.assertEqual(self.generator.model_name, "gemini-3-flash-preview")

    @patch.object(AISolutionGenerator, "_generate_content")
    def test_fallback_on_503_overloaded(self, mock_generate):
        mock_response = MagicMock()
        mock_response.text = json.dumps({"solutions": {"python": "print('ok')"}})
        mock_generate.side_effect = [
            RuntimeError("503 UNAVAILABLE: This model is currently experiencing high demand"),
            mock_response,
        ]
        self.generator.import_error = None
        self.generator.client = MagicMock()
        self.generator.model_name = "gemini-3.8-flash"

        res = self.generator._generate_with_backoff("test prompt", 1)
        self.assertEqual(res, mock_response)
        self.assertEqual(self.generator.model_name, "gemini-3-flash-preview")

    @patch.object(AISolutionGenerator, "_find_codex_binary", return_value="/usr/local/bin/codex")
    @patch.object(AISolutionGenerator, "_generate_with_codex")
    def test_solve_with_codex_mock(self, mock_codex, _mock_bin):
        codex_gen = AISolutionGenerator(provider="codex")
        codex_gen.batch_delay = 0.0
        mock_codex.return_value = json.dumps({
            "approach": "Codex Hash Map Approach",
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "solutions": {"python": "print('codex')"},
        })

        result = codex_gen.generate_solution(self.sample_problem)
        self.assertIsNotNone(result)
        self.assertEqual(result["approach"], "Codex Hash Map Approach")
        self.assertEqual(result["solutions"]["python"], "print('codex')")

    @patch.object(AISolutionGenerator, "_find_codex_binary", return_value="/usr/local/bin/codex")
    @patch.object(AISolutionGenerator, "_generate_with_codex")
    def test_full_regeneration_requests_fresh_metadata_even_with_existing_post(self, mock_codex, _mock_bin):
        """When only_missing is False, Batch 1 must request fresh metadata instead of reusing existing approach."""
        codex_gen = AISolutionGenerator(provider="codex")
        codex_gen.batch_delay = 0.0
        prompts_seen = []

        def fake_codex(prompt, batch_idx):
            prompts_seen.append(prompt)
            if batch_idx == 1:
                return json.dumps({
                    "approach": "Fresh Approach",
                    "time_complexity": "O(n)",
                    "space_complexity": "O(1)",
                    "solutions": {"cpp": "cpp", "java": "java", "python": "py", "python3": "py3", "c": "c", "csharp": "cs", "javascript": "js"},
                })
            return json.dumps({"solutions": {"go": "go"}})

        mock_codex.side_effect = fake_codex
        problem = dict(
            self.sample_problem,
            only_missing=False,
            existing_ai_solution={
                "approach": "Stale Old Approach",
                "time_complexity": "O(n^2)",
                "space_complexity": "O(n)",
                "solutions": {"python": "old_py"},
            },
        )
        result = codex_gen.generate_solution(problem)
        self.assertEqual(result["approach"], "Fresh Approach")
        self.assertIn('"time_complexity"', prompts_seen[0])
        self.assertNotIn("Stale Old Approach", prompts_seen[0])

    @patch.object(AISolutionGenerator, "_find_codex_binary", return_value="/usr/local/bin/codex")
    @patch.object(AISolutionGenerator, "_generate_with_codex")
    def test_only_missing_skips_already_solved_batches(self, mock_codex, _mock_bin):
        """When only_missing is True, batches whose languages are already valid must be skipped."""
        codex_gen = AISolutionGenerator(provider="codex")
        codex_gen.batch_delay = 0.0
        mock_codex.return_value = json.dumps({
            "solutions": {
                "ruby": "rb", "scala": "sc", "rust": "rs", "racket": "rk", "erlang": "er", "elixir": "ex"
            }
        })

        existing_sols = {
            "cpp": "ok", "java": "ok", "python": "ok", "python3": "ok", "c": "ok", "csharp": "ok", "javascript": "ok",
            "typescript": "ok", "php": "ok", "swift": "ok", "kotlin": "ok", "dart": "ok", "go": "ok",
            "ruby": "// Generation failed for Ruby",
        }
        problem = dict(
            self.sample_problem,
            only_missing=True,
            existing_ai_solution={
                "approach": "Existing Valid Approach",
                "time_complexity": "O(n)",
                "space_complexity": "O(n)",
                "solutions": existing_sols,
            },
        )
        result = codex_gen.generate_solution(problem)
        self.assertEqual(mock_codex.call_count, 1)
        self.assertEqual(result["approach"], "Existing Valid Approach")
        self.assertEqual(result["solutions"]["ruby"], "rb")
        self.assertEqual(result["solutions"]["cpp"], "ok")

    @patch.object(AISolutionGenerator, "_load_snippet")
    def test_clean_code_fallback_maps_go_to_golang_snippet(self, mock_load_snippet):
        """Fallback indent unit detection must map 'go' -> 'golang' when loading snippet."""
        mock_load_snippet.return_value = "func solve() int {\n  return 0\n}"
        ai_code = "func solve() int {\n          x := 1\n          return x\n}"
        cleaned = self.generator._clean_code(ai_code, "two-sum", "go", "2026-12-01")
        for call in mock_load_snippet.call_args_list:
            self.assertEqual(call.args[1], "golang")
        self.assertIn("  x := 1", cleaned)

    @patch("solve_with_ai.time.sleep")
    @patch.object(AISolutionGenerator, "_generate_content")
    def test_failed_empty_candidates_still_respects_batch_delay(self, mock_generate, mock_sleep):
        """Empty candidates in Batch 1 must still sleep batch_delay before Batch 2."""
        empty_resp = MagicMock()
        empty_resp.candidates = []
        del empty_resp.usage_metadata

        ok_resp = MagicMock()
        ok_resp.candidates = [MagicMock()]
        ok_resp.candidates[0].finish_reason = 1
        ok_resp.text = json.dumps({"approach": "Ok", "solutions": {"go": "func f() {}"}})
        del ok_resp.usage_metadata

        mock_generate.side_effect = [empty_resp, ok_resp, ok_resp]
        self.generator.import_error = None
        self.generator.client = MagicMock()
        self.generator.batch_delay = 15.0

        self.generator.solve_with_gemini(self.sample_problem)
        self.assertEqual(mock_sleep.call_count, 2)
        mock_sleep.assert_called_with(15.0)

    def test_parse_json_response_raw_json_with_embedded_fences_and_invalid_unicode_escape(self):
        """Raw JSON containing markdown fences in strings and invalid \\u escapes (e.g. \\union) should parse cleanly."""
        raw = (
            '{"approach": "Use \\union and ```python\\n{1}\\n``` example.", '
            '"time_complexity": "O(n)", "space_complexity": "O(1)", '
            '"solutions": {"python": "def f():\\n    return 1"}}'
        )
        parsed = self.generator.parse_json_response(raw)
        self.assertNotIn("_parse_error", parsed)
        self.assertIn("\\union", parsed["approach"])
        self.assertEqual(parsed["solutions"]["python"], "def f():\n    return 1")

    @patch.object(AISolutionGenerator, "_find_agy_binary", return_value="/Users/test/.local/bin/agy")
    @patch("solve_with_ai.subprocess.run")
    def test_generate_with_agy_parses_json_envelope_and_flags(self, mock_run, _mock_bin):
        """_generate_with_agy must run in /tmp with --print= and parse the JSON envelope response."""
        inner_payload = json.dumps({
            "approach": "AGY Hash Map",
            "time_complexity": "O(n)",
            "space_complexity": "O(n)",
            "solutions": {"python": "print('agy')"},
        })
        mock_proc = MagicMock()
        mock_proc.returncode = 0
        mock_proc.stderr = ""
        mock_proc.stdout = json.dumps({
            "conversation_id": "conv-123",
            "status": "SUCCESS",
            "response": inner_payload,
            "usage": {"input_tokens": 100, "thinking_tokens": 0, "output_tokens": 20, "total_tokens": 120},
        })
        mock_run.return_value = mock_proc

        agy_gen = AISolutionGenerator(provider="agy")
        agy_gen.batch_delay = 0.0
        result = agy_gen.generate_solution(self.sample_problem)

        self.assertIsNotNone(result)
        self.assertEqual(agy_gen.model_name, AISolutionGenerator.AGY_MODEL)
        self.assertEqual(result["approach"], "AGY Hash Map")
        self.assertEqual(result["solutions"]["python"], "print('agy')")

        first_call = mock_run.call_args_list[0]
        cmd = first_call.args[0]
        self.assertEqual(first_call.kwargs["cwd"], "/tmp")
        self.assertIn("--disable-slash-commands", cmd)
        self.assertIn("--sandbox", cmd)
        self.assertTrue(any(arg.startswith("--print=") for arg in cmd))

    @patch.object(AISolutionGenerator, "_find_agy_binary", return_value="/Users/test/.local/bin/agy")
    @patch("solve_with_ai.subprocess.run")
    def test_generate_with_agy_handles_error_envelope_with_prefix_line(self, mock_run, _mock_bin):
        """Non-SUCCESS agy envelope (even with leading error line) must raise RuntimeError."""
        mock_proc = MagicMock()
        mock_proc.returncode = 1
        mock_proc.stderr = ""
        mock_proc.stdout = (
            'error: quota exceeded\n'
            '{"status":"ERROR","response":"","error":"Quota limit reached"}'
        )
        mock_run.return_value = mock_proc

        agy_gen = AISolutionGenerator(provider="agy")
        with self.assertRaises(RuntimeError) as ctx:
            agy_gen._generate_with_agy("prompt", 1)
        self.assertIn("Quota limit reached", str(ctx.exception))

    @patch.object(AISolutionGenerator, "_find_agy_binary", return_value="/Users/test/.local/bin/agy")
    @patch("solve_with_ai.subprocess.run")
    def test_agy_uses_low_for_easy_medium_and_medium_for_hard(self, mock_run, _mock_bin):
        """AGY must route Easy/Medium to gemini-4-hydrogen-low and Hard to gemini-4-hydrogen-medium unless overridden."""
        mock_proc = MagicMock()
        mock_proc.returncode = 0
        mock_proc.stderr = ""
        mock_proc.stdout = json.dumps({
            "status": "SUCCESS",
            "response": json.dumps({"approach": "Ok", "solutions": {"python": "return 1"}}),
        })
        mock_run.return_value = mock_proc

        # Easy / Medium -> gemini-4-hydrogen-low
        gen_med = AISolutionGenerator(provider="agy")
        gen_med.batch_delay = 0.0
        gen_med.generate_solution({**self.sample_problem, "difficulty": "Medium"})
        self.assertEqual(gen_med.model_name, "gemini-4-hydrogen-low")

        # Hard -> gemini-4-hydrogen-medium
        gen_hard = AISolutionGenerator(provider="agy")
        gen_hard.batch_delay = 0.0
        gen_hard.generate_solution({**self.sample_problem, "difficulty": "Hard"})
        self.assertEqual(gen_hard.model_name, "gemini-4-hydrogen-medium")
        hard_cmd = mock_run.call_args_list[-1].args[0]
        self.assertEqual(hard_cmd[hard_cmd.index("--model") + 1], "gemini-4-hydrogen-medium")

        # Explicit model override must win even on Hard
        gen_override = AISolutionGenerator(provider="agy", model_name="claude-sonnet-5-5-low")
        gen_override.batch_delay = 0.0
        gen_override.generate_solution({**self.sample_problem, "difficulty": "Hard"})
        self.assertEqual(gen_override.model_name, "claude-sonnet-5-5-low")

if __name__ == '__main__':
    unittest.main()
