# Local Context Compressor

CLI tool that compresses long documents while maintaining RAG (Retrieval-Augmented Generation) capability. Ideal for developers working with LLMs that have context window limits.

## Problem

LLM context windows are expensive ($), and local AI models have limited memory. When you need to feed long documents to an AI, you're often forced to:
- Pay premium prices for large context windows
- Manually truncate important information
- Lose key details from your documents

## Solution

`local-context-compressor` is a CLI tool that:
1. **Summarizes** the document automatically
2. **Extracts** key passages that retain semantic value
3. **Outputs** a lightweight, RAG-ready format

## Installation

```bash
pip install -e .
```

## Usage

```bash
# Compress a markdown file
compress input.md

# Save output to file
compress input.md -o compressed.md

# Verbose output with details
compress input.md -o compressed.md -v
```

## Example

**Input** (long document):
```
# Large Technical Document

This document describes the entire architecture of our system...

[5000+ lines of content...]
```

**Output**:
```markdown
# Summary

[Auto-generated summary capturing main points]

# Key Excerpts

## 1. Critical configuration details...
## 2. Important API endpoints...
## 3. Key security considerations...
```

## Features

- ✅ Extracts key sentences using position & keyword heuristics
- ✅ Generates extractive summary
- ✅ Supports Markdown and TXT files
- ✅ Zero dependencies (pure Python)
- ✅ Fast and lightweight

## Demo

```bash
# Create a test file
echo "This is a test document. It contains important information about the system. 
The system has three main components: API, Database, and Cache. 
Critical: Always use authentication. 
Security is essential for production deployments.
Therefore, implement proper error handling.
However, performance must be monitored.
Because users depend on uptime.
The main purpose is data processing." > test.md

# Run compressor
compress test.md -v
```

## How It Works

1. **Sentence Extraction**: Splits document into sentences, scores by position and keywords
2. **Summary Generation**: Takes first sentence + middle sections
3. **Output Format**: Markdown with summary + ranked excerpts

## Limitations (MVP)

- Extractive (not generative) summarization
- Simple heuristic-based extraction
- No semantic embeddings yet

## Roadmap

- [ ] Add semantic similarity using sentence-transformers
- [ ] Support more file formats (PDF, HTML)
- [ ] Configurable extraction parameters
- [ ] RAG index generation (FAISS)

## License

MIT
