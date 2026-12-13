import os

LINE = (
    "The print was one line. The other 399 tell it which of 14 "
    "environments it is allowed to say hello in."
)

def main():
    # One line of print, 399 lines of permission.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
