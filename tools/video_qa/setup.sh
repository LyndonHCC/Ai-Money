#!/usr/bin/env bash
# One-time setup for the video QA tools (pose, face and cut tools).
set -e
command -v apt-get >/dev/null && (apt-get update -q >/dev/null 2>&1; apt-get install -y -q libegl1 libgles2 ffmpeg >/dev/null 2>&1 || true)
pip install -q opencv-python-headless mediapipe numpy pillow soundfile scipy matplotlib librosa 2>&1 | tail -1 || true
mkdir -p "$(dirname "$0")/models"
cd "$(dirname "$0")/models"
[ -f pose_landmarker.task ] || curl -sSL -o pose_landmarker.task https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_full/float16/latest/pose_landmarker_full.task
[ -f face_landmarker.task ] || curl -sSL -o face_landmarker.task https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/latest/face_landmarker.task
ls -la
