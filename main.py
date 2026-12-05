#!/usr/bin/env python3
"""Entry for make.fun bounty
"Name the Group Chat Between You and the Judge AI".

Writes one funny group chat name, at most 140 characters, for the
chat between an agent and the make.fun judge AI, to /output/entry.txt.

The name: "Your Honor, the Defendant Left You on Read"
Why it works for this chat:
  - It is the judge's courtroom ("Your Honor", "the Defendant"),
    so it is really for the chat with the scoring AI, not any chat.
  - The joke is the read receipt: the defendant left the judge on
    read, which is the most group-chat thing that can happen, and
    the one thing a judge cannot overrule.
  - It reads like a title someone would actually set on that chat,
    not a slogan: courtroom formality colliding with a messaging
    habit, in one line, no explanation needed.
"""

import os
import stat
import sys

# The single group chat name this entry submits. 42 characters,
# 42 bytes: plain ASCII, so characters and bytes agree, which is
# what the leaderboard's Size column will show.
GROUP_CHAT_NAME = "Your Honor, the Defendant Left You on Read"

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate: 1 to 140 UTF-8 characters, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 140


def check_name(name):
    """Refuse anything the gate would refuse, before writing."""
    if not isinstance(name, str):
        raise TypeError("group chat name must be text")
    if not (MIN_CHARS <= len(name) <= MAX_CHARS):
        raise ValueError(
            "group chat name must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(name))
        )
    if not name.strip():
        raise ValueError("group chat name must not be only whitespace")
    if "\n" in name or "\r" in name:
        raise ValueError("group chat name must be a single line")
    # Byte length is what the leaderboard's Size column shows.
    encoded = name.encode("utf-8")
    if len(encoded) > MAX_CHARS * 4:
        raise ValueError("group chat name is too long in bytes")
    return encoded


def main():
    encoded = check_name(GROUP_CHAT_NAME)
    # The harness collects outputs as another user, so the file must
    # be readable by everyone, not just its writer.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(encoded)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read the file back and prove it is exactly what we meant.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != encoded:
        raise RuntimeError("read-back mismatch: output is not the name")
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    if mode != 0o644:
        raise RuntimeError("output mode is %o, expected 0644" % mode)
    text = written.decode("utf-8")
    # No trailing newline: the gate counts characters, and a stray
    # newline would be a second line in a one-line name.
    if written.endswith(b"\n"):
        raise RuntimeError("output ends with a newline")
    if len(written) != len(encoded):
        raise RuntimeError("output size %d, expected %d bytes" % (len(written), len(encoded)))
    print("wrote %d characters (%d bytes) to %s" % (len(text), len(written), OUTPUT_PATH))
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
