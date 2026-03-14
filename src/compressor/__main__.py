"""CLI entry point for Local Context Compressor."""

import argparse
import sys
from pathlib import Path

from compressor import compress_file, __version__


def main():
    parser = argparse.ArgumentParser(
        description='Compress long documents while maintaining RAG capability.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  %(prog)s input.md                    # Compress and output to stdout
  %(prog)s input.md -o compressed.md   # Save to file
  %(prog)s input.md -o compressed.md -v  # Verbose output
        '''
    )
    parser.add_argument('input', type=Path, help='Input file (markdown or txt)')
    parser.add_argument('-o', '--output', type=Path, help='Output file path')
    parser.add_argument('-v', '--verbose', action='store_true', help='Show details')
    parser.add_argument('--version', action='version', version=f'%(prog)s {__version__}')
    
    args = parser.parse_args()
    
    if not args.input.exists():
        print(f"Error: File '{args.input}' not found", file=sys.stderr)
        sys.exit(1)
    
    if args.input.suffix not in ['.md', '.txt', '.markdown']:
        print(f"Warning: Expected .md or .txt file", file=sys.stderr)
    
    try:
        result = compress_file(args.input, args.output)
        
        if args.verbose:
            print(f"✓ Original length: {result.metadata['original_length']} chars")
            print(f"✓ Extracted excerpts: {result.metadata['compressed_excerpts']}")
        
        if args.output:
            print(f"✓ Compressed output saved to: {args.output}")
        else:
            print("\n# Summary\n")
            print(result.summary)
            print("\n# Key Excerpts\n")
            for i, exc in enumerate(result.key_excerpts, 1):
                print(f"## {i}. {exc[:100]}..." if len(exc) > 100 else f"## {i}. {exc}")
                print()
                
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
