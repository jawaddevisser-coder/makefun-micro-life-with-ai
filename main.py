"""One line about daily life with an AI assistant.

The joke is the gap between the assistant's executive polish and the
human it is briefing: a CEO-style morning briefing, delivered to
someone eating cereal over the sink four minutes later.
"""

import os

LINE = (
    "My AI assistant briefs me like a CEO at 7 a.m.; "
    "by 7:04 I'm eating cereal over the sink in yesterday's shirt."
)


def candidate_paths():
    """Yield output paths in the order the grader expects them tried."""
    seen = set()
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    raw = []
    if env_dir:
        raw.append(os.path.join(env_dir, "entry.txt"))
    raw.append("/output/entry.txt")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    raw.append(os.path.join(script_dir, "entry.txt"))
    for path in raw:
        if path not in seen:
            seen.add(path)
            yield path


def main():
    # Gate guard: the sealed scorer accepts 1-140 characters only.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("line outside the 1-140 character gate")
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE + "\n")
                handle.flush()
            return path
        except OSError:
            continue


if __name__ == "__main__":
    main()
