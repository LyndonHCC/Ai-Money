# Start here

This kit teaches Claude Code how to make short vertical product videos: studying a reference, making realistic stills, copying movement, natural voices, lip sync, sound, checks and finishing.

## Put it in your repository
**Easiest:** open Claude Code on your repository, attach `video-starter-kit.zip`, and paste the prompt below.

**By hand:** unzip it and copy everything into the top folder of your repository, including the hidden `.claude` folder. If you already have a `CLAUDE.md` or `.claude/settings.json`, merge them instead of replacing them. Commit, push, and start a new session.

## Connect your own accounts
In Claude: Settings, then Connectors.
- **Higgsfield** (needed): images, video, voices, upscaling. Uses your own credits.
- **Shopify** (optional): store pages.
- **AutoDS** (optional): suppliers and product research.
- **Apify** (optional): finding popular videos. Save its token as a secret in the environment settings, never in a file.

## Preview videos
Three more zips hold small copies of 169 finished videos: `previews-1-concepts.zip`, `previews-2-products.zip` and `previews-3-products.zip`. Keep them on your computer to watch. To let Claude see one, attach that single video and say what you want changed. They do not need to go in the repository.

## The prompt
```
Set up this repository as my video ad studio.

1. If I attached video-starter-kit.zip, unzip it in a temporary folder and look through it. Then copy its contents into the top folder of this repository, including the hidden .claude folder. If a file already exists here, merge the two and keep my content. Remove nothing of mine.
2. Read CLAUDE.md, START_HERE.md, the agents in .claude/agents, the skills in .claude/skills, hooks/README.md and concepts/README.md. Search library/lessons/full-log.md when you need it, do not read it all at once. CLAUDE.md is your working memory from now on.
3. Run the first-run setup in START_HERE.md and tell me in plain words what works and what is missing.
4. Commit and push, so every new session starts with this knowledge.
5. Then ask me, in one short message, for what section 14 of CLAUDE.md needs: my product, my buyers, my characters, which brands or songs I have permission to use, and my credit budget per video. Save my answers there.

How I want you to work:
- Study a reference video fully before you make anything.
- Show me still pictures, the spoken lines, voice samples and one cost estimate together. After I say yes, finish the video without asking again unless it would cost more.
- Check your own work with the agents and fix problems before I see it.
- Be honest about what is weak or could not be checked.
- Whenever I correct you or approve something, save it in CLAUDE.md and push it.

Do not spend any credits during setup.
```

After setup, a normal request looks like this: *"Remake this video with my product. Same movements and timing. She says: '...'. No music."* and attach the video.

## First-run setup (for Claude)
1. `bash tools/video_qa/setup.sh`, then `python3 -c "import mediapipe, cv2, soundfile, scipy, librosa"`.
2. `ffmpeg -version`. Install ffmpeg if it is missing.
3. Test one tool on any short clip: `python3 tools/video_qa/cuts.py CLIP.mp4`.
4. Check the Higgsfield connector with its `balance` tool. The connector may have any name.
5. The voice tools also need `pip install faster-whisper demucs`; install these the first time a video has speech, because they are large. `tools/voice_likeness.py` needs `resemblyzer`.
6. If something cannot be installed or a site is blocked, say which one and carry on with the rest.

## What is inside
| Folder | What it is |
|---|---|
| `CLAUDE.md` | The method and rules. Loaded in every session |
| `.claude/agents/` | Seven reviewers: `render-gatekeeper`, `prompt-director`, `realism-check`, `human-eye`, `lipsync-check`, `sound-check`, `sound-match` |
| `.claude/skills/` | `/recreate-reference-video` and `/store-page-replicator` |
| `tools/` | Measuring tools for cuts, movement, lips, voices and sound; upload helpers |
| `library/environments/` | How real places look and work, so scenes do not look fake |
| `library/reference-study/` | What makes reference ads work, plus the lip-sync and voice studies |
| `hooks/` | Opening ideas |
| `concepts/` | Every video concept so far, with beats, lines and method. Start with its README |
| `characters/` | The original characters and how to keep them the same |
| `library/lessons/full-log.md` | The full diary: every video, what failed, what was approved |
| `library/older-reference-notes/`, `library/niche-research/` | Earlier video notes and research on cup warmers |
| `jobs/` | Worked examples: beat sheets, movement tables, full prompts |
| `products/` | Empty, for your own product pictures |

The studies mention videos and job numbers from the original projects. They are there as evidence for the rules; the job numbers will not open in another account.
