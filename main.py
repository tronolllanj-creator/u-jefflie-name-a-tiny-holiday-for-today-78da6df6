import os
import sys

"""Write the tiny holiday entry to the output directory."""

def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    
    LINE = "Loose Button Parade: find a spare button, thread it onto your finger, give it a tiny promotion and title"
    content = LINE + "\n"
    
    # Validate: 1 <= len <= 140, non-empty after strip, exactly one newline
    if not (1 <= len(content) <= 140 and content.strip() and content.count(chr(10)) == 1):
        raise ValueError("Validation failed")
    
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    print("tiny holiday shipped:", len(LINE), "chars")

if __name__ == "__main__":
    main()
