# AI Video Factory — GitHub Actions edition

This beginner-friendly version uses GitHub Actions as the cloud scheduler, so your Android phone does not need to keep Termux running.

## What it does
- Runs daily at 9:00 AM India time (GitHub scheduled workflows can be delayed).
- Rotates topics from `topics.txt`.
- Creates a dated project folder containing a video-writing brief and asset folders.
- Saves the new project back into this repository.
- Can also be started manually from the Actions tab using "Run workflow".

## What it does not do yet
It does not generate AI scripts, images, voiceovers, finished MP4s or publish videos. Those need separate AI/media services and may have usage limits. This is the free scheduling and project-preparation foundation.

## Privacy
Do not commit passwords, private tokens, personal information or API keys. A public repository can be viewed by anyone.

## Setup
Upload all files and folders from this package into the root of your existing `ai-video-factory` repository, preserving `.github/workflows/daily.yml`.

Then open the repository's **Actions** tab. If GitHub asks to enable workflows, enable them. Open **Daily AI Video Project** and choose **Run workflow** to test it. The daily schedule is set to 9:00 AM India time.

GitHub may delay scheduled jobs, and scheduled workflows can be disabled by GitHub in some inactive public repositories. Check the Actions tab if a run does not appear.
