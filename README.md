# AI Editorial Platform

## Overview

AI Editorial Platform is a modular Python application that discovers news,
researches topics using multiple LLMs, generates original articles,
optimizes them for SEO, and publishes them to WordPress.

---

## Technology Stack

- Python 3.12
- AsyncIO
- HTTPX
- Pydantic
- OpenAI
- Anthropic
- Gemini
- Trafilatura
- Feedparser
- WordPress REST API

---

## Setup

```bash
git clone <repository>

cd ai-editorial-platform

uv sync
```

Activate the virtual environment.

macOS/Linux

```bash
source .venv/bin/activate
```

Run the application.

```bash
python -m app.main
```

Run tests.

```bash
pytest
```
