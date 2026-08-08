[![CI Test Suite](https://github.com/yutaka0830/arxiv-miner/actions/workflows/test.yml/badge.svg)](https://github.com/yutaka0830/arxiv-miner/actions)
![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

`arxiv-miner` is a fast Python CLI tool to retrieve, extract, and analyze research trends directly from the **arXiv API**.

## Features
- Search papers by query without an API key.
- Extract frequent keywords and author stats using Pandas & NumPy.
- Export publication records to CSV.

## Quick Start
```bash
uv run arxiv-miner --query "quantum computing" --num 30 --output quantum.csv
uv sync
uv run pytest
uv run mypy src/
cat << 'EOF' > LICENSE
MIT License

Copyright (c) 2026 arxiv-miner developers

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
