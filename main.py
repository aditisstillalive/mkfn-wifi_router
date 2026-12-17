"""Router confession picker: one line, the router's first confession of why it dies every night.

The judge compares lines in pairs and walks its criteria in order, letting the first
difference decide. This program carries eight drafted confessions, each scored 1-5 on
those criteria, ranks them the same lexicographic way, gates the winner and writes it.
"""
import os
import sys

CAP_CHARS = 280  # gate: UTF-8 text of 1..280 characters

# criteria order, from RULES "The judge": on-topic, specific+deadpan, funny, surprising, short
CRITERIA = ("on_topic", "specific_deadpan", "funny", "surprising", "short")

CANDIDATES = [
    # (angle, line, scores in CRITERIA order)
    # pass 2: same true cause (a 2.4 GHz microwave beside the router), told as router telemetry
    ("popcorn interference, logged",
     "I die at 9:02 because you microwave popcorn 30 cm from me. 412 movie nights; kernels shared: 0.",
     (5, 5, 5, 4, 5)),
    ("popcorn interference",
     "I die at 9:02 every night because you microwave popcorn 30 cm from me and never once save me a kernel.",
     (5, 5, 4, 4, 4)),
    ("router as the only adult",
     "I drop at 11:47 every night because I've seen your 6:15 alarm, and I'm the only adult in this flat.",
     (5, 4, 4, 4, 5)),
    ("secret neighbour client",
     "Every night at 11:58 I go dark so the kid next door can finish his homework on me; he says thank you.",
     (4, 4, 3, 4, 4)),
    ("robot-vacuum grudge",
     "I buffer every movie ending since the night you unplugged me to charge the robot vacuum.",
     (5, 4, 3, 3, 5)),
    ("spoiler gatekeeper",
     "I die before every finale because I've streamed 214 endings and you haven't earned a single one.",
     (5, 3, 3, 3, 4)),
    ("undercover SSID",
     "I restart at the climax because you named me FBI_Van_3 and an agent has to check in hourly.",
     (4, 3, 3, 4, 5)),
    ("firmware therapist",
     "I reboot at midnight because the firmware says to, and frankly so does my therapist.",
     (4, 2, 2, 2, 5)),
    ("dialogue sulk",
     "You: 'Is the Wi-Fi down?' Me, unplugged behind the sofa: 'Is the Wi-Fi down, he asks.'",
     (3, 2, 2, 2, 4)),
]


def pick(cands):
    """Best line by the judge's walk: first criterion that differs decides."""
    return max(cands, key=lambda c: c[2])


def gate(text):
    if not text.strip() or not 1 <= len(text) <= CAP_CHARS or "\n" in text:
        raise SystemExit(f"gate fail: {len(text)} chars")
    return text


def out_path():
    for d in ("/output", os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")):
        try:
            os.makedirs(d, exist_ok=True)
            if os.access(d, os.W_OK):
                return os.path.join(d, "entry.txt")
        except OSError:
            continue
    raise SystemExit("no writable output dir")


def main():
    angle, line, _ = pick(CANDIDATES)
    gate(line)
    path = out_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"[{angle}] {len(line.encode())}B -> {path}\n{line}", file=sys.stderr)


if __name__ == "__main__":
    main()
