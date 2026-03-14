"""Local Context Compressor - Core compression logic."""

import re
from dataclasses import dataclass
from pathlib import Path
from typing import List


@dataclass
class CompressedDocument:
    """Compressed document with RAG capability."""
    summary: str
    key_excerpts: List[str]
    metadata: dict


def extract_key_sentences(text: str, top_n: int = 10) -> List[str]:
    """Extract most important sentences using simple heuristics."""
    # Split into sentences
    sentences = re.split(r'(?<=[.!?])\s+', text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 20]
    
    if not sentences:
        return []
    
    # Score sentences by: length, keywords, position
    scored = []
    keywords = {'important', 'key', 'main', 'critical', 'essential', 
                'summary', 'conclusion', 'therefore', 'however', 'because'}
    
    for i, sent in enumerate(sentences):
        score = 0
        # Prefer middle sections (often contain key info)
        position_bonus = 1.0 - abs(0.5 - i/len(sentences)) * 0.5
        score += position_bonus
        # Bonus for keywords
        words = sent.lower().split()
        score += sum(0.1 for w in words if w in keywords)
        # Slight bonus for medium length
        if 50 < len(sent) < 200:
            score += 0.2
        scored.append((score, sent))
    
    scored.sort(reverse=True)
    return [s for _, s in scored[:top_n]]


def generate_summary(text: str, max_length: int = 500) -> str:
    """Generate a simple extractive summary."""
    sentences = re.split(r'(?<=[.!?])\s+', text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 20]
    
    if not sentences:
        return text[:max_length]
    
    # Take first sentence + key sentences from middle
    summary_parts = [sentences[0]] if sentences else []
    
    # Add sentences from 30% to 70% of document
    if len(sentences) > 3:
        middle_start = len(sentences) // 3
        middle_end = len(sentences) * 2 // 3
        summary_parts.extend(sentences[middle_start:middle_end])
    
    summary = ' '.join(summary_parts)
    
    if len(summary) > max_length:
        summary = summary[:max_length].rsplit(' ', 1)[0] + '...'
    
    return summary


def compress_document(text: str, max_excerpts: int = 10) -> CompressedDocument:
    """Compress a document while maintaining RAG capability."""
    summary = generate_summary(text)
    key_excerpts = extract_key_sentences(text, top_n=max_excerpts)
    
    return CompressedDocument(
        summary=summary,
        key_excerpts=key_excerpts,
        metadata={
            'original_length': len(text),
            'compressed_excerpts': len(key_excerpts)
        }
    )


def compress_file(input_path: Path, output_path: Path = None) -> CompressedDocument:
    """Compress a file and optionally save output."""
    text = input_path.read_text(encoding='utf-8')
    result = compress_document(text)
    
    if output_path:
        output_path.write_text(
            f"# Summary\n\n{result.summary}\n\n"
            f"# Key Excerpts\n\n" + 
            '\n\n'.join(f"## Excerpt {i+1}\n{exc}" for i, exc in enumerate(result.key_excerpts)) +
            f"\n\n<!-- Metadata: {result.metadata} -->",
            encoding='utf-8'
        )
    
    return result
