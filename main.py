import os

ENTRY = "Restart required to update. Your 40 unsaved tabs, half-written email, and one good idea will not be coming with you."

def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
