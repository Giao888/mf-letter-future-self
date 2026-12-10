"""Letter to Your Future Self: One Crypto Lesson.

Entry for make.fun's "Letter to Your Future Self: One Crypto Lesson"
bounty. The program holds the letter as one text and writes it to
entry.txt in the harness output directory, where the judge reads it.

The letter is about one specific lesson: selling at the bottom
because a group chat was panicking, even though the writer had done
the research and had a plan. The fix the letter leaves behind is
concrete -- write the exit price down before buying, and read your
own handwriting instead of the chat when fear arrives.
"""

import os

LETTER = (
    "Dear future me \u2014 Remember the night at 2 a.m. you sold at the "
    "bottom because the group chat was screaming? You had done the "
    "research, you had a plan, and you threw it away for a screenshot "
    "of someone else's panic. The lesson isn't 'never sell.' It's this: write "
    "your exit price down before you buy, and when fear arrives, read "
    "your own handwriting instead of the chat. You already paid for "
    "this lesson once. Don't pay tuition twice. \u2014 Past you, still "
    "learning."
)

ENTRY_FILENAME = "entry.txt"
MAX_CHARS = 500


def letter():
    """Return the letter, word for word.

    It must stay UTF-8 text of 1-500 characters and not only white
    space: the gate refuses anything longer or blank. It must read as
    a letter to the writer's future self -- an address, one memory,
    one lesson, a closing -- not as an essay or a list of tips.
    """
    text = LETTER
    assert text.strip(), "the letter must not be only white space"
    assert 1 <= len(text) <= MAX_CHARS, "the letter must fit the gate"
    return text


def save_letter(directory):
    """Write the letter to entry.txt inside directory.

    Written as UTF-8 with no trailing newline, so the bytes on disk
    are exactly the letter and nothing else.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(letter())


def main():
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is only the
    # fallback for running this file by hand.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    save_letter(output_dir)


if __name__ == "__main__":
    main()
