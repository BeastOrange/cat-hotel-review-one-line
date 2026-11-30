import os
import sys

LINE = "Heated lap suite was divine until the mattress claimed its leg fell asleep and evicted VIP clientele onto bare hardwood like cheap luggage. 1/5"


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()
