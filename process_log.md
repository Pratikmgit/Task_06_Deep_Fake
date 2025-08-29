# Process Log

## Goal
Create a believable, clearly disclosed **synthetic audio interview** from Task 05 findings.

## Tools Tried
- pyttsx3 (offline TTS)
- pydub + ffmpeg (assembly, light mastering)
- (optional) Audacity for manual polish
- (optional) Piper TTS if you want higher-quality local voices

## Steps I Took
1) Prepared `interview.yaml` from Task 05 findings.
2) Ran TTS per line (different voices, speeds).
3) Added short silences between lines.
4) Assembled and lightly normalized audio to comfortable levels.
5) Auto-generated `.srt` captions from the script timing.
6) (Optional) Rendered static-image video with ffmpeg.

## What worked / What didn’t
- Worked: clear separation of host/guest, high-intelligibility pace.
- Didn’t: (note anything you ran into, e.g., system voices limited, ffmpeg path issues).

## Time Spent
- Planning: __
- Scripting: __
- Audio generation: __
- Fixes & assembly: __

## Asset Credits
- Background image: (source / URL if used)

## Notes
Add any reflections on ethics, disclosure, or error cases.
