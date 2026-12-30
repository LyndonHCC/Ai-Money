#!/usr/bin/env bash
# Runs at the start of every Claude Code session in this repo (any person, any environment).
# Installs the video QA dependencies once; quick no-op when they are already there.
cd "$(dirname "$0")/../.." || exit 0
egl_ok() { ! command -v ldconfig >/dev/null || [ "$(uname)" != Linux ] || ldconfig -p | grep -q libEGL.so.1; }
if egl_ok && command -v ffmpeg >/dev/null && python3 -c "import mediapipe, cv2, soundfile, scipy, librosa" >/dev/null 2>&1; then exit 0; fi
echo "Installing video QA tools (tools/video_qa/setup.sh), first run only..."
bash tools/video_qa/setup.sh >/dev/null 2>&1 || echo "video QA setup did not finish: run 'bash tools/video_qa/setup.sh' (Linux) or install opencv-python-headless mediapipe soundfile scipy matplotlib with pip."
exit 0
