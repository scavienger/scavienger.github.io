# LeetCode Daily Challenge Blog

Automated Jekyll blog hosted on GitHub Pages (`https://scavienger.github.io`) that fetches each day's LeetCode Daily Challenge at **00:00 UTC**, generates solutions in **19 programming languages** with complexity analysis, and publishes them automatically.

## Features

- **Automated Daily Publishing**: GitHub Actions runs daily at `00:00 UTC` to fetch the challenge, generate solutions, and push to `master`.
- **19 Programming Languages**: C++, Java, Python, Python3, C, C#, JavaScript, TypeScript, PHP, Swift, Kotlin, Dart, Go, Ruby, Scala, Rust, Racket, Erlang, and Elixir — rendered with Pure CSS tabs, saved language preference, and one-click code copy.
- **Dual AI Provider Strategy**:
  - **GitHub Actions (Daily Automation)**: Google Gemini (`gemini-3.8-flash`, automatic fallback to `gemini-3-flash-preview` on `429`/`503`) via `google-genai` (`v1beta`).
  - **Local Follow-up**: Antigravity CLI (`--provider agy`, using `gemini-4-hydrogen-low` for Easy/Medium and `gemini-4-hydrogen-medium` for Hard, overridable via `--model`, e.g. `claude-sonnet-5-5-low`) to backfill missed dates without consuming the Gemini free-tier daily quota (`--provider codex` also remains optionally supported).
- **Editorial UI & Discovery**:
  - Light/Dark mode with system preference detection and anti-flash loading
  - Home page with cascading Year/Month filters, difficulty pills, personal Solved/Bookmark filters, and live search
  - **Calendar** (`/calendar/`): 52-week contribution-style activity heatmap
  - **Topics** (`/topics/`): Interactive algorithmic topic browser with problem share breakdown
  - **Global Quick Search**: `Cmd+K` / `Ctrl+K` / `/` command palette powered by `/search.json`
  - **RSS / Atom Feed**: Daily challenge feed published at `/feed.xml`

## Project Structure

```text
scavienger.github.io/
├── .github/workflows/
│   ├── leetcode-daily.yml         # Daily 00:00 UTC automated post generation
│   ├── generate-post-by-date.yml  # Manual post generation / regeneration (single date or range)
│   └── ci.yml                     # Python pytest & Jekyll build verification
├── _includes/                     # Header, head, TOC, dark mode toggle, search palette
├── _layouts/                      # Editorial home & post detail layouts
├── _posts/_daily/YYYY/MM/DD/      # Generated posts ({slug}.md) and official code templates (*.txt)
├── _sass/                         # Editorial light/dark stylesheets
├── assets/                        # SCSS entrypoint, favicon, and vanilla JS modules
├── data/daily_challenges.json     # Cached date -> LeetCode problem mapping
├── scripts/
│   ├── prompts/                   # External prompt templates (metadata + code-only batches)
│   ├── generate_posts.py          # Unified CLI (fetch, cache, solve, render)
│   ├── solve_with_ai.py           # Batched Gemini / AGY / Codex solution generator
│   ├── generate_post.py           # Jekyll markdown post renderer
│   └── requirements.txt           # Python dependencies
├── tests/                         # Pytest unit test suite
├── index.md / calendar.md / tags.md / search.json
├── _config.yml / Gemfile / pytest.ini
├── AGENTS.md                      # Single source of truth for AI agents & maintainers
└── CLAUDE.md                      # Pointer to AGENTS.md for Claude Code
```

## Quick Start (GitHub Setup)

1. **GitHub Pages**: `Settings` → `Pages` → Source: `Deploy from a branch`, Branch: `master` / `/ (root)`.
2. **Actions Permissions**: `Settings` → `Actions` → `General` → Workflow permissions: `Read and write permissions`.
3. **API Secret**: `Settings` → `Secrets and variables` → `Actions` → add `GEMINI_API_KEY` from [Google AI Studio](https://aistudio.google.com/app/apikey).

## Local Development

### Prerequisites

- Python 3.11+
- Ruby 3.2+ and Bundler (for local Jekyll preview)

### Python Environment & Tests

```bash
python3 -m venv venv
./venv/bin/pip install -r scripts/requirements.txt pytest

# Run unit tests
./venv/bin/pytest -v
```

### Generate or Backfill Posts

```bash
# List dates missing a post file or missing AI solutions (newest first)
./venv/bin/python scripts/generate_posts.py --list-missing

# Generate with Gemini API (uses GEMINI_API_KEY from env or .env)
./venv/bin/python scripts/generate_posts.py 2026-12-01

# Generate a date range
./venv/bin/python scripts/generate_posts.py 2026-12-01 2026-12-05

# Local follow-up with Antigravity CLI (does not consume Gemini free-tier API quota)
./venv/bin/python scripts/generate_posts.py --provider agy 2026-12-02

# Fill only failed/missing language batches on an existing post
./venv/bin/python scripts/generate_posts.py --provider agy --only-missing 2026-12-11
```

### Preview Site Locally

```bash
bundle install
bundle exec jekyll serve
# Open http://localhost:4000
```

## GitHub Actions Workflows

- **LeetCode Daily Challenge** (`leetcode-daily.yml`): Runs daily at `00:00 UTC` (also supports manual `workflow_dispatch`) and commits new posts to `master`.
- **Generate or Regenerate Posts** (`generate-post-by-date.yml`): Manual trigger accepting `date`, optional `end_date`, and `only_missing` (boolean) to backfill or regenerate posts.
- **CI** (`ci.yml`): Runs `pytest` and `bundle exec jekyll build --strict_front_matter` on code, template, or config changes.

## Documentation & Agent Guide

For architecture rules, model/quota policies, prompt engineering guidelines, and Liquid/indentation safeguards, see **[AGENTS.md](AGENTS.md)**.

## License

MIT License
