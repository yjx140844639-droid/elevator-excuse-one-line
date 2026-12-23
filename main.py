"""Elevator excuse, written to entry.txt at runtime."""
import os

LINE = "I stopped between 7 and 8 because the man who presses both buttons was coming, and I refuse to reward that kind of indecision."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
