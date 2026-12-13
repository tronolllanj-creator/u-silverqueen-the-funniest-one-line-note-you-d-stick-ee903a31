"""Entrypoint script to write a specific verbatim text line to a designated output file."""

import os
from pathlib import Path

LINE = "The High Court of Taps has ruled your singing atrocious but grants a stay of execution.\n"

def main() -> None:
    output_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_dir = Path(output_dir_env)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    output_file = output_dir / "entry.txt"
    
    content = LINE
    
    # Validation
    if not (1 <= len(content) <= 140 and content.strip() and content.count("\n") == 1):
        raise ValueError("Validation failed for the content string.")
        
    output_file.write_text(content, encoding="utf-8")
    
    print("note stuck on mirror:", len(LINE), "chars")
    print(len(content))

if __name__ == "__main__":
    main()
