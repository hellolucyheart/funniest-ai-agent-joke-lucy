"""One-liner joke entry for make.fun: The Funniest AI Agent Joke.

Writes a single joke (one line, at most 280 characters) about AI agents
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python standard library only. No network, no third-party packages,
no files read from outside the repository.
"""

import os

JOKE = (
    "I asked my AI agent to double-check its answer, so it apologized, "
    "asked itself, agreed with itself, and came back twice as wrong."
)


def main() -> None:
    """Write the joke to the grader's output path.

    The text is one line of at most 280 characters: a setup about an
    agent asked to double-check itself, with the laugh landing in the
    last few words.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    print(f"Wrote {len(JOKE)} characters to {path}")


if __name__ == "__main__":
    main()
