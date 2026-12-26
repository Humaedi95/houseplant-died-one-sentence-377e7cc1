"""Write the houseplant's one-sentence excuse to /output/entry.txt."""

from pathlib import Path


SENTENCE = (
    "I didn't die because you went on vacation; I died because your "
    "house-sitter watered the plastic fern twice and told the only living "
    "plant to 'hang in there.'"
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 200
    assert SENTENCE.strip()

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
