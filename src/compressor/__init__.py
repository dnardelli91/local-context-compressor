"""Local Context Compressor - CLI tool for document compression with RAG capability."""

__version__ = '0.1.0'

from compressor.compressor import compress_file, compress_document, CompressedDocument

__all__ = ['compress_file', 'compress_document', 'CompressedDocument', '__version__']
