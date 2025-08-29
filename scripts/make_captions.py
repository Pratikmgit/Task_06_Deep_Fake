import argparse, yaml
from datetime import timedelta

MS_PER_WORD = 400  # ~150wpm baseline

def ms_to_timestamp(ms):
    td = timedelta(milliseconds=ms)
    s = str(td)
    if '.' not in s:
        s += '.000'
    h, m, rest = s.split(':')
    sec, ms_part = rest.split('.')
    return f"{int(h):02d}:{int(m):02d}:{int(sec):02d},{int(ms_part[:3]):03d}"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="interview.yaml")
    ap.add_argument("--audio", required=True, help="final audio (unused for now)")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    t = 0
    idx = 1
    entries = []
    for turn in cfg["script"]:
        text = f"{turn['speaker'].upper()}: {turn['text']}"
        duration = max(1200, len(turn["text"].split()) * MS_PER_WORD)
        start = t
        end = t + duration
        entries.append((idx, start, end, text))
        idx += 1
        t = end + int(turn.get("pause_after_ms", 250))

    with open(args.out, "w", encoding="utf-8") as f:
        for idx, s, e, text in entries:
            f.write(f"{idx}\n{ms_to_timestamp(s)} --> {ms_to_timestamp(e)}\n{text}\n\n")

    print("Wrote", args.out)

if __name__ == "__main__":
    main()
