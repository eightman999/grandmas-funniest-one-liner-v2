import os

TEXT = "I made too much soup again, come over, and bring that nice boy from the pharmacy, he has kind eyes and a car."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
