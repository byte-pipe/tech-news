# Daily Tech Scraper

Collects tech news from multiple sources (GitHub trending, HackerNews, Dev.to, Reddit, TLDR, hnrss, RSS feeds), saves the full article text, and writes AI summaries and daily digests.

## Setup

```bash
uv sync
```

Summaries use a local [Ollama](https://ollama.com) model by default (see `scraper/config/models.yaml`). The Anthropic API is available via `summarize-anthropic`.

## Daily routine

```bash
uv run scraper scrape              # scrape all default sources + fetch article content
uv run scraper summarize           # summarize today's content (skips already-summarized files)
uv run scraper digest              # build the daily digest from the summaries
uv run scraper morning             # git pull, scrape/summarize if needed, digest, git push
```

Add `--quiet` to any command for script/automation output.

## Commands

| Command                    | Purpose                                                                    |
| -------------------------- | -------------------------------------------------------------------------- |
| `scrape`                   | Scrape the default sources (github, hackernews_api, devto, reddit, tldr, hnrss, newsfeed) |
| `summarize`                | Summarize one date (`--date`, `--days-back`, `--model`, `--force`, `--list-dates`) |
| `summarize-batch`          | Summarize several dates (`--days-back`, `--start-date/--end-date`, `--skip-existing`, `--force`) |
| `summarize-anthropic`      | Summarize using the Anthropic API                                          |
| `digest`                   | Generate the daily digest (`--force` to regenerate)                        |
| `morning`                  | Pull, generate the digest, push                                            |
| `health`                   | Check dependencies and configuration (`-v`, `--json`, `--strict`)          |
| `analytics`                | Charts from `data/links.csv`                                               |
| `backfill-links`           | Rebuild `links.csv` from existing JSON data                                |

Summaries are reused only when a non-empty summary from the **same model** already exists, so an interrupted run resumes where it stopped and a model change regenerates them. `--force` redoes everything; `--skip-existing` (batch) skips dates that are already complete.

## Data layout

New data is written flat, one folder per day:

```
data/YYYY-MM-DD/
  raw/  content/  summaries/  digest.md  <source>.json
```

Older days may be archived by month (`data/YYYY-MM/YYYY-MM-DD/`) or by year and month (`data/YYYY/YYYY-MM/YYYY-MM-DD/`). All commands find a date in any of the three layouts (`scraper/utils/paths.py`), so you can aggregate old folders without breaking anything.

## Development

```bash
uv run pytest                      # tests (coverage config in pytest.ini)
uv run pre-commit run --all-files  # black, isort, flake8 and hygiene hooks
```
