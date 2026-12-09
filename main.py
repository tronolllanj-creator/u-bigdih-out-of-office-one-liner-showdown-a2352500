"""Write one out-of-office line to /output/entry.txt.

The line is embedded below because the grading sandbox
has no network access.
"""

import os
import sys

ENTRY_TEXT = """I'm away until Monday, mostly trying to convince my cat Dave that he doesn't need to supervise my blinking."""

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    
    length = len(ENTRY_TEXT)
    if not (1 <= length <= 120) or not ENTRY_TEXT.strip():
        raise SystemExit("Error: ENTRY_TEXT must be between 1 and 120 characters and not only whitespace.")
    
    os.makedirs(out_dir, exist_ok=True)
    
    file_path = os.path.join(out_dir, 'entry.txt')
    with open(file_path, 'w', encoding='utf-8', newline='') as f:
        f.write(ENTRY_TEXT)
        
    print(f"Wrote {length} characters to {file_path}")

if __name__ == '__main__':
    main()
