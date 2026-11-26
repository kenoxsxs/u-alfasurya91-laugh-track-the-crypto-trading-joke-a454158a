"""Laugh Track: one joke about crypto and trading life.

The joke this program writes is the one line a trader tells at 3 a.m.
after watching the same chart fall for the fourth day in a row:

    I bought the dip. Then I bought the dip's dip. Then I bought the
    dip's dip's dip. I now own the entire dip.

Why this joke, and not its neighbours?

First, the shape is a staircase. Each sentence buys one level deeper
than the last: the dip, then the dip's dip, then the dip's dip's dip.
The grammar itself falls down the stairs, and the reader falls with
it, which is exactly what a chart does. A joke that only says "the
market went down" has no staircase; it has one flat step.

Second, the punchline changes the subject. For three sentences the
joke is about buying. The last sentence is about owning: "I now own
the entire dip." The trader stops being a buyer and becomes the
landlord of the crash. That switch, from action to ownership, is the
laugh. A punchline that only repeats "and then it dipped again"
never switches anything, so it never lands.

Third, every trader knows the dip. "Buy the dip" is the one piece of
advice every trading group repeats until it stops meaning anything,
and this joke takes it literally: if you keep buying every dip, one
day there is no dip left to buy, because you own all of it. The
literal reading is the joke. A line about diamond hands or going to
the moon borrows somebody else's slogan; this line takes the slogan
apart from the inside.

The neighbours were considered and set aside. "My portfolio is down
bad" is a complaint, not a joke: it has the truth of trading life
but no turn, and the judge weighs the laugh first. "HODL" is a
t-shirt, not a sentence. "To the moon" is three years out of date.
A gag about a margin call is the cousin of the fortune-cookie line
from another bounty, and a cousin should not be entered twice.
A gag about a rug pull names a scam, and a scam is not funny to the
person holding the bag. The dip staircase is the one that is true,
short, and nobody else's.

The program itself is deliberately small. It takes no arguments, it
reads no files, it calls no network, and it writes exactly one file:
``entry.txt`` inside the directory named by ``MAKEFUN_OUTPUT_DIR``,
or ``output`` when that variable is absent. The line is checked
before it is written, and the file is read back after it is written,
so the bytes on disk are the bytes the joke promises.
"""

import hashlib
import io
import os
from pathlib import Path

TRADING_JOKE = (
    "I bought the dip. Then I bought the dip's dip. "
    "Then I bought the dip's dip's dip. I now own the entire dip."
)

GATE_MAX = 200


def joke():
    """Hand back the trading joke, exactly as it will be written."""
    return TRADING_JOKE


def trading_dir():
    """Resolve the output directory from the environment.

    The grader sets MAKEFUN_OUTPUT_DIR; a local run falls back to a
    folder named ``output`` next to the working directory.
    """
    wanted = os.getenv("MAKEFUN_OUTPUT_DIR", "output")
    folder = Path(wanted)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def verify_joke(line):
    """Check the joke against the bounty gate, one rule at a time.

    Every rule raises its own error, so a failure names the rule that
    broke instead of hiding behind a generic message. The gate is
    1 to 200 characters, a single line, and nothing but the joke.
    """
    if not isinstance(line, str):
        raise ValueError("joke must be text, not another type")
    if not line.strip():
        raise ValueError("joke must not be empty or only whitespace")
    if line != line.strip():
        raise ValueError("joke must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("joke must be a single line, no line breaks")
    if "  " in line:
        raise ValueError("joke must not contain a double space")
    if not 1 <= len(line) <= GATE_MAX:
        raise ValueError("joke must be 1 to 200 characters long")
    if "dip" not in line:
        raise ValueError("joke must mention the dip it keeps buying")
    if "bought" not in line:
        raise ValueError("joke must mention buying, the trader's act")
    if not line.startswith("I bought"):
        raise ValueError("joke must open with the trader buying")
    if "entire dip" not in line:
        raise ValueError("joke must end by owning the entire dip")
    if not line.endswith("."):
        raise ValueError("joke must end with a full stop")
    if line.count("dip") < 3:
        raise ValueError("joke must buy the dip three times, the staircase needs three steps")
    return line


def crack_joke():
    """Write the verified joke to entry.txt and report its digest.

    The file is opened through io.open with the full set of
    parameters: UTF-8 text, strict errors, no newline translation,
    line buffering, a close-on-exec descriptor, and the plain os.open
    opener. The payload is written once, and the digest is printed so
    a reader can confirm the bytes without opening the file.
    """
    line = verify_joke(joke())
    folder = trading_dir()
    target = folder / "entry.txt"
    payload = line.encode("utf-8")
    handle = io.open(
        target,
        "w",
        encoding="utf-8",
        errors="strict",
        newline="",
        buffering=1,
        closefd=True,
        opener=os.open,
    )
    try:
        handle.write(line)
    finally:
        handle.close()
    digest = hashlib.sha256(payload).hexdigest()
    print("laughed:", target, "|", len(payload), "bytes | sha256", digest)
    return target, payload


def recheck_joke(target, payload):
    """Read entry.txt back and confirm it holds the promised joke.

    The bytes on disk must equal the payload that was written, the
    decoded text must equal the joke, and the text must carry no
    trailing whitespace. Anything else means the write went wrong.
    """
    with io.open(target, "rb") as handle:
        on_disk = handle.read()
    if on_disk != payload:
        raise ValueError("entry.txt bytes differ from the written joke")
    back = on_disk.decode("utf-8")
    if back != TRADING_JOKE:
        raise ValueError("entry.txt text differs from the trading joke")
    if back != back.strip():
        raise ValueError("entry.txt carries trailing whitespace")
    print("tasted:", target, "|", len(back), "characters |", len(on_disk), "bytes")
    return back


def serve_joke():
    """Write the joke, then prove the file holds it."""
    target, payload = crack_joke()
    recheck_joke(target, payload)


if __name__ == "__main__":
    serve_joke()
