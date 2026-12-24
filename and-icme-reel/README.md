# Andiçmə Reel (repost without "8 noyabr")

- Source: https://www.instagram.com/reel/CzWhlE6s1kp/ (arazfm.az, best available 720x1280, 60.4 s).
- User's request: Full HD, no "8 noyabr", start directly with Ilham Aliyev instead of the Şuşa still.
- Edit: audio from 4.6 s (the oath's first word starts at 4.75 s); picture from frame 161 (5.367 s),
  first clean frame held for 23 frames with a 9-frame fade-in. Upscaled to 1080x1920. Rest unchanged.

```
ffmpeg -i src.mp4 -filter_complex "[0:v]trim=start_frame=161,setpts=PTS-STARTPTS,fps=30,tpad=start=23:start_mode=clone,fade=in:0:9,scale=1080:1920:flags=lanczos,unsharp=5:5:0.35:5:5:0,format=yuv420p,setsar=1[v];[0:a]atrim=start=4.6,asetpts=PTS-STARTPTS,afade=t=in:d=0.12[a]" -map "[v]" -map "[a]" -c:a aac -b:a 192k -ar 44100 -c:v libx264 -preset fast -crf 16 -maxrate 14M -bufsize 28M -movflags +faststart ArazFM_Reel_FullHD.mp4
```

Instagram download: `yt-dlp <reel URL>` first hit the login wall, then worked on a retry shortly after.
