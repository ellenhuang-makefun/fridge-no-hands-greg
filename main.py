import os
ENTRY = "2 AM: you hid your brother's birthday cake in me, "
ENTRY += "then told him I ate the corner. "
ENTRY += "I have no hands, Greg."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
