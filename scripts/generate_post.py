#!/usr/bin/env python3
"""
Jekyll Post Generator for LeetCode Daily Question
Generates a markdown post from LeetCode question data
"""

import json
import sys
import os
import re
from datetime import datetime
from dateutil import parser as date_parser
import yaml


class PostGenerator:
    """Generates Jekyll markdown posts"""

    def __init__(self, posts_dir=None):
        # Default to _posts/_daily if not specified
        if posts_dir is None:
            posts_dir = os.path.join("_posts", "_daily")
        self.posts_dir = posts_dir

    def generate_post(self, question_data):
        """Generate a Jekyll post from question data"""
        try:
            # Parse date
            question_date = date_parser.parse(question_data['date'])
            date_str = question_date.strftime('%Y-%m-%d')
            slug = question_data.get('slug') or question_data.get('title_slug') or self._sanitize_filename(question_data['title'])

            # Build nested path: _posts/_daily/YYYY/MM/DD/<slug>.md
            post_dir = os.path.join(
                self.posts_dir,
                question_date.strftime('%Y'),
                question_date.strftime('%m'),
                question_date.strftime('%d'),
            )
            filename = f"{slug}.md"
            filepath = os.path.join(post_dir, filename)

            # Ensure posts directory exists
            os.makedirs(post_dir, exist_ok=True)

            # Generate post content
            content = self._generate_content(question_data, date_str)

            # Write post
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)

            print(f"Post generated: {filepath}")
            return filepath

        except Exception as e:
            print(f"Error generating post: {e}", file=sys.stderr)
            return None

    def _sanitize_filename(self, title):
        """Convert title to filename-safe format"""
        # Remove special characters and convert to lowercase
        safe = re.sub(r'[^\w\s-]', '', title.lower())
        # Replace spaces with hyphens
        safe = re.sub(r'[\s_]+', '-', safe)
        # Remove leading/trailing hyphens
        safe = safe.strip('-')
        return safe

    def _clean_html_content(self, html_content):
        """Clean HTML content for markdown"""
        # Basic HTML to markdown conversion
        # Remove HTML tags but keep content
        content = re.sub(r'<strong>(.*?)</strong>', r'**\1**', html_content)
        content = re.sub(r'<em>(.*?)</em>', r'*\1*', content)
        content = re.sub(r'<code>(.*?)</code>', r'`\1`', content)
        content = re.sub(r'<pre>(.*?)</pre>', r'```\n\1\n```', content, flags=re.DOTALL)
        content = re.sub(r'<p>(.*?)</p>', r'\1\n\n', content, flags=re.DOTALL)
        content = re.sub(r'<ul>', '\n', content)
        content = re.sub(r'</ul>', '\n', content)
        content = re.sub(r'<li>(.*?)</li>', r'- \1', content)
        content = re.sub(r'<sup>(.*?)</sup>', r'^\1', content)
        content = re.sub(r'<sub>(.*?)</sub>', r'_\1', content)
        content = re.sub(r'&nbsp;', ' ', content)
        content = re.sub(r'&lt;', '<', content)
        content = re.sub(r'&gt;', '>', content)
        content = re.sub(r'&amp;', '&', content)
        content = re.sub(r'&quot;', '"', content)

        # Remove any remaining HTML tags
        content = re.sub(r'<[^>]+>', '', content)

        return content.strip()

    def _escape_liquid(self, text):
        """Escape Liquid template delimiters ({{ and {%) so Jekyll does not parse them."""
        if not text or not isinstance(text, str):
            return text
        return re.sub(r'(\{\{|\{%)', r'{% raw %}\1{% endraw %}', text)

    def _escape_raw_code(self, code):
        """Prevent literal '{% endraw %}' inside code blocks from closing the surrounding {% raw %} tag."""
        if not code or not isinstance(code, str):
            return ""
        return re.sub(
            r'\{%\s*endraw\s*%\}',
            lambda m: '{% endraw %}{{ "' + m.group(0) + '" }}{% raw %}',
            code,
        )

    @staticmethod
    def _get_model_emoji(model_name):
        """Return display emoji for an AI model name."""
        return '✨' if 'gemini' in str(model_name or '').lower() else '🤖'

    def _generate_code_tabs(self, solutions, suffix=''):
        """Generate Pure CSS tabs for multi-language code

        Args:
            solutions: Dictionary of language code solutions
            suffix: Optional suffix for unique IDs when multiple tab sets exist
        """
        # Language configurations: (key, display name, code fence)
        # All 19 languages supported by LeetCode
        languages = [
            ('cpp', 'C++', 'cpp'),
            ('java', 'Java', 'java'),
            ('python', 'Python', 'python'),
            ('python3', 'Python3', 'python'),
            ('c', 'C', 'c'),
            ('csharp', 'C#', 'csharp'),
            ('javascript', 'JavaScript', 'javascript'),
            ('typescript', 'TypeScript', 'typescript'),
            ('php', 'PHP', 'php'),
            ('swift', 'Swift', 'swift'),
            ('kotlin', 'Kotlin', 'kotlin'),
            ('dart', 'Dart', 'dart'),
            ('go', 'Go', 'go'),
            ('ruby', 'Ruby', 'ruby'),
            ('scala', 'Scala', 'scala'),
            ('rust', 'Rust', 'rust'),
            ('racket', 'Racket', 'racket'),
            ('erlang', 'Erlang', 'erlang'),
            ('elixir', 'Elixir', 'elixir')
        ]

        valid_langs = [
            (lang_key, lang_name, fence)
            for lang_key, lang_name, fence in languages
            if isinstance(solutions.get(lang_key), str)
        ]

        # Start the tabs container
        tabs_html = ['<div class="code-tabs" markdown="0">\n']

        # Create radio inputs (hidden) with unique names and IDs
        radio_name = f"code-lang{suffix}"
        for i, (lang_key, _, _) in enumerate(valid_langs):
            checked = ' checked' if i == 0 else ''
            tabs_html.append(f'  <input type="radio" name="{radio_name}" id="lang-{lang_key}{suffix}"{checked}>\n')

        # Create tab labels
        tabs_html.append('  <div class="tab-labels">\n')
        for lang_key, lang_name, _ in valid_langs:
            tabs_html.append(f'    <label for="lang-{lang_key}{suffix}">{lang_name}</label>\n')
        tabs_html.append('  </div>\n\n')

        # Create tab content panels
        for lang_key, _, fence in valid_langs:
            code = self._escape_raw_code(solutions[lang_key].strip())
            tabs_html.append(f'  <div class="tab-panel" data-lang="{lang_key}">\n\n')
            tabs_html.append('{%% highlight %s %%}\n' % fence)
            tabs_html.append('{% raw %}\n')
            tabs_html.append(code + '\n')
            tabs_html.append('{% endraw %}\n')
            tabs_html.append('{% endhighlight %}\n\n')
            tabs_html.append('  </div>\n\n')

        tabs_html.append('</div>\n')

        return ''.join(tabs_html)

    def _generate_content(self, question_data, date_str):
        """Generate the markdown content"""
        title = question_data['title']
        difficulty = question_data['difficulty']
        # Content is HTML returned from the LeetCode GraphQL API
        content = question_data.get('content', '')
        images = question_data.get('images', [])
        topics = question_data.get('topics', [])
        hints = question_data.get('hints', [])
        code_template = question_data.get('code_template', '')
        leetcode_url = question_data['link']
        question_id = question_data.get('question_id', '')

        # Build frontmatter
        frontmatter_lines = [
            "---",
            f'layout: post',
            f'title: {json.dumps(title, ensure_ascii=False)}',
            f'date: {date_str} 09:00:00 +0900',
            f'categories: [LeetCode, {difficulty}]',
            f'tags: {json.dumps(topics, ensure_ascii=False)}',
            f'difficulty: {difficulty}',
            f'leetcode_url: {leetcode_url}',
        ]

        # Persist AI solutions into frontmatter for safe regeneration/merging
        ai_solutions = question_data.get('ai_solutions', [])
        if ai_solutions:
            dumped = yaml.safe_dump(ai_solutions, allow_unicode=True, sort_keys=False)
            indented = "\n".join(f"  {line}" if line.strip() else line for line in dumped.splitlines())
            frontmatter_lines.append("ai_solutions:")
            frontmatter_lines.append(indented)

        frontmatter_lines.append("---")
        frontmatter_lines.append("")
        frontmatter = "\n".join(frontmatter_lines)

        # Build post body
        body_parts = []

        # Problem header
        body_parts.append(f"## Problem #{question_id}: {self._escape_liquid(title)}\n")
        body_parts.append(f"**Difficulty:** {difficulty}\n")

        if topics:
            body_parts.append(f"**Topics:** {', '.join(topics)}\n")

        # Problem description
        body_parts.append("## Problem Description\n")
        body_parts.append(self._escape_liquid(content) + "\n")

        # Add images if any
        if images:
            body_parts.append("### Illustrations\n")
            for img in images:
                src = img.get('src', '')
                alt = img.get('alt', 'Problem Image')
                body_parts.append(f"![{alt}]({src})\n")

        # Hints section
        if hints:
            body_parts.append("## Hints\n")
            for i, hint in enumerate(hints, 1):
                cleaned_hint = self._escape_liquid(self._clean_html_content(hint))
                body_parts.append(f"{i}. {cleaned_hint}\n")

        # AI Solution section - support both single and multiple solutions
        ai_solution = question_data.get('ai_solution', {})
        ai_solutions = question_data.get('ai_solutions', [])

        if ai_solutions:
            # Prefer Gemini-only solutions if present
            gemini_only = [s for s in ai_solutions if "gemini" in str(s.get("model", "")).lower()]
            if gemini_only:
                ai_solutions = gemini_only

        # Multi-solution block only when there are truly multiple entries
        if ai_solutions and len(ai_solutions) > 1:
            body_parts.append("## 🤖 AI-Generated Solutions\n")
            body_parts.append("We've generated solutions using multiple AI models. Click to expand each solution:\n")

            for idx, solution in enumerate(ai_solutions):
                model_name = solution.get('model', 'AI')
                # Support both 'generated_at' (from solve_with_ai.py) and 'timestamp' (legacy)
                timestamp = solution.get('generated_at') or solution.get('timestamp') or datetime.now().strftime('%Y-%m-%d %H:%M:%S')

                emoji = self._get_model_emoji(model_name)

                # Create collapsible section with proper structure
                is_first = idx == 0
                open_attr = ' open' if is_first else ''
                body_parts.append(f'\n<details class="ai-solution-card"{open_attr} markdown="1">')
                body_parts.append('<summary class="ai-solution-header">')
                body_parts.append(f'  <span class="ai-model-badge">{emoji} Solution from <strong>{model_name}</strong></span>')
                body_parts.append(f'  <small class="solution-timestamp">({timestamp})</small>')
                body_parts.append('</summary>\n')
                body_parts.append('<div class="ai-solution-content">\n')

                # Approach
                body_parts.append("### Approach\n")
                body_parts.append(f"{self._escape_liquid(solution.get('approach', 'No approach provided'))}\n")

                # Code with multi-language tabs
                body_parts.append("### Code\n")
                solutions_code = solution.get('solutions', {})
                if solutions_code and isinstance(solutions_code, dict):
                    # Use unique ID for each AI model's tabs
                    body_parts.append(self._generate_code_tabs(solutions_code, suffix=f"-{model_name.replace('.', '-')}"))
                else:
                    # Fallback
                    code = self._escape_raw_code(solution.get('code', '# No code provided'))
                    body_parts.append("{% raw %}")
                    body_parts.append("```python")
                    body_parts.append(code)
                    body_parts.append("```")
                    body_parts.append("{% endraw %}\n")

                # Complexity Analysis
                body_parts.append("### Complexity Analysis\n")
                body_parts.append(f"- **Time Complexity:** {self._escape_liquid(solution.get('time_complexity', 'N/A'))}\n")
                body_parts.append(f"- **Space Complexity:** {self._escape_liquid(solution.get('space_complexity', 'N/A'))}\n")

                body_parts.append('</div>')
                body_parts.append('</details>\n')

        else:
            if not ai_solution and ai_solutions:
                ai_solution = ai_solutions[0]

        if ai_solution:
            # Old format: single AI solution
            # Get model name (new format) or fallback to provider (old format)
            model_name = ai_solution.get('model')
            if not model_name:
                # Fallback for old format
                provider = ai_solution.get('provider', 'AI').upper()
                model_name = {
                    'GEMINI': 'gemini-3.8-flash'
                }.get(provider, 'AI')

            emoji = self._get_model_emoji(model_name)

            body_parts.append(f"## {emoji} AI-Generated Solution ({model_name})\n")

            # Approach
            body_parts.append("### Approach\n")
            body_parts.append(f"{self._escape_liquid(ai_solution.get('approach', 'No approach provided'))}\n")

            # Code with multi-language tabs
            body_parts.append("### Code\n")
            solutions = ai_solution.get('solutions', {})
            if solutions and isinstance(solutions, dict):
                # Generate Pure CSS tabs for multiple languages
                body_parts.append(self._generate_code_tabs(solutions))
            else:
                # Fallback for old format (single Python code)
                code = self._escape_raw_code(ai_solution.get('code', '# No code provided'))
                body_parts.append("{% raw %}")
                body_parts.append("```python")
                body_parts.append(code)
                body_parts.append("```")
                body_parts.append("{% endraw %}\n")

            # Complexity Analysis
            body_parts.append("### Complexity Analysis\n")
            body_parts.append(f"- **Time Complexity:** {self._escape_liquid(ai_solution.get('time_complexity', 'N/A'))}")
            body_parts.append(f"- **Space Complexity:** {self._escape_liquid(ai_solution.get('space_complexity', 'N/A'))}\n")
        else:
            # Fallback: manual solution template
            body_parts.append("## Solution\n")
            body_parts.append("### Approach\n")
            body_parts.append("TODO: Add solution approach here.\n")

            body_parts.append("### Code\n")
            body_parts.append("{% raw %}")
            body_parts.append("```python")
            if code_template:
                body_parts.append(self._escape_raw_code(code_template))
            else:
                body_parts.append("# Solution code here")
            body_parts.append("```")
            body_parts.append("{% endraw %}\n")

            # Complexity analysis
            body_parts.append("### Complexity Analysis\n")
            body_parts.append("- **Time Complexity:** O(?)\n")
            body_parts.append("- **Space Complexity:** O(?)\n")

        return frontmatter + "\n" + "\n".join(body_parts)


def main():
    """Main function"""
    if len(sys.argv) > 1:
        # Read from file if provided
        with open(sys.argv[1], 'r', encoding='utf-8') as f:
            question_data = json.load(f)
    else:
        # Read from stdin
        question_data = json.load(sys.stdin)

    generator = PostGenerator()
    result = generator.generate_post(question_data)

    if result:
        return 0
    else:
        return 1


if __name__ == "__main__":
    sys.exit(main())
