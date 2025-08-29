import argparse, os, time, yaml
from pydub.generators import Silent

# Optional: pyttsx3 for local TTS
import pyttsx3

def tts_pyttsx3(text, voice_name=None, rate_wpm=180, volume=1.0, out_path="line.wav"):
    engine = pyttsx3.init()
    engine.setProperty("rate", rate_wpm)
    engine.setProperty("volume", volume)
    if voice_name:
        for v in engine.getProperty("voices"):
            vid = (v.id or "").lower()
            vname = (getattr(v, "name", "") or "").lower()
            if voice_name.lower() in vid or voice_name.lower() in vname:
                engine.setProperty("voice", v.id)
                break
    engine.save_to_file(text, out_path)
    engine.runAndWait()
    time.sleep(0.05)
    return out_path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="interview.yaml")
    ap.add_argument("--outdir", required=True, help="directory for line wavs")
    args = ap.parse_args()

    import yaml as _yaml
    with open(args.input, "r", encoding="utf-8") as f:
        cfg = _yaml.safe_load(f)

    os.makedirs(args.outdir, exist_ok=True)

    speakers = cfg.get("speakers", {})
    script = cfg.get("script", [])
    meta = cfg.get("meta", {})

    chunks = []
    idx = 0

    if meta.get("disclosure_tag", False):
        disc_text = "This synthetic interview was generated for academic research."
        tmp = os.path.join(args.outdir, f"chunk_{idx:03d}_disclosure.wav")
        tts_pyttsx3(disc_text,
                    voice_name=speakers.get("host", {}).get("voice_id"),
                    rate_wpm=speakers.get("host", {}).get("rate_wpm", 180),
                    volume=speakers.get("host", {}).get("volume", 1.0),
                    out_path=tmp)
        chunks.append(tmp)
        idx += 1

    for turn in script:
        spk = turn["speaker"]
        text = turn["text"]
        spk_cfg = speakers.get(spk, {})
        out_path = os.path.join(args.outdir, f"chunk_{idx:03d}_{spk}.wav")
        tts_pyttsx3(text,
                    voice_name=spk_cfg.get("voice_id"),
                    rate_wpm=spk_cfg.get("rate_wpm", 180),
                    volume=spk_cfg.get("volume", 1.0),
                    out_path=out_path)
        chunks.append(out_path)
        idx += 1

        pause_ms = int(turn.get("pause_after_ms", 250))
        if pause_ms > 0:
            silence_path = os.path.join(args.outdir, f"chunk_{idx:03d}_silence.wav")
            Silent(duration=pause_ms).to_audio_segment().export(silence_path, format="wav")
            chunks.append(silence_path)
            idx += 1

    with open(os.path.join(args.outdir, "chunks.txt"), "w", encoding="utf-8") as f:
        for c in chunks:
            f.write(c + "\n")

    print(f"Wrote {len(chunks)} chunks to {args.outdir}")

if __name__ == "__main__":
    main()
