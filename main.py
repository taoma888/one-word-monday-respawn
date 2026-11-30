import os

WORD = "respawn"

def main():
    out_path = "/output/entry.txt"
    # Fallback for local testing when /output is not writable
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(WORD)
    except OSError:
        alt = os.path.join(os.path.dirname(__file__), "output", "entry.txt")
        os.makedirs(os.path.dirname(alt), exist_ok=True)
        with open(alt, "w", encoding="utf-8") as f:
            f.write(WORD)

if __name__ == "__main__":
    main()
