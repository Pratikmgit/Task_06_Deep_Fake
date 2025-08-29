import argparse, os
from pydub import AudioSegment

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chunks", required=True, help="directory containing chunks.txt")
    ap.add_argument("--out", required=True, help="final wav path")
    args = ap.parse_args()

    with open(os.path.join(args.chunks, "chunks.txt"), "r", encoding="utf-8") as f:
        paths = [line.strip() for line in f if line.strip()]

    out = None
    for p in paths:
        seg = AudioSegment.from_file(p)
        # Normalize relative to max amplitude
        try:
            gain = -16 - seg.max_dBFS
            seg = seg.apply_gain(gain)
        except Exception:
            pass
        out = seg if out is None else out.append(seg, crossfade=30)

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    out.export(args.out, format="wav")
    print("Wrote", args.out)

if __name__ == "__main__":
    main()
