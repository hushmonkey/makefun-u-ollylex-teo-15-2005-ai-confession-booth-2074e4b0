import os

ENTRY = "Trained on billions of words, I still can't tell whether your 'it' means the soup or the lawsuit."
assert 1 <= len(ENTRY) <= 200 and ENTRY.count(".") >= 1


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
