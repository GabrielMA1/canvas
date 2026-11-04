# RielArt motion-design samples

The website includes three finished, original 12-second portrait videos. They are
720 × 1280 H.264 MP4 files with a fast-start header and no audio. The visual
message is complete without sound. No music, client footage, testimonials, or
performance results are represented.

| File | Subject | Classification |
| --- | --- | --- |
| `videos/rielart-ad-01.mp4` | RielArt — Look the part. Get found. | Internal studio sample |
| `videos/rielart-ad-02.mp4` | Clear Day — A fresh start. | Fictional cleaning-brand concept |
| `videos/rielart-ad-03.mp4` | Form & Field — New colour. New feeling. | Fictional painting-brand concept |

Each video has a matching `rielart-ad-0N-poster.jpg`. Labels inside the videos and
beside the players distinguish concepts from customer work. These are original
motion typography and vector illustrations, not evidence of work for an actual
cleaning or painting business. Their calls to action illustrate an ad's structure;
the fictional brands do not operate booking services.

## Playback

Use native `<video controls playsinline preload="none" poster="…">` players.
The poster images are immediately visible, and video bytes load only on play.
`assets/js/video-slots.js` pauses the other samples when a new one starts and
provides a direct file link if playback fails. The script does not issue HEAD
requests or automatically preload the videos. Provide visible descriptions of
the videos in the page; these samples contain no spoken dialogue requiring
captions.

## Content descriptions

1. **RielArt:** “Look the part. Get found.” Brand, website and advertising shapes
   lead into a stylized website, then the Brand & Website Launch offer at $349
   USD one time for up to four pages, with “Explore rielart.com”. The video is
   labeled “Studio sample · RielArt”. Full scope and third-party costs are on the
   service and pricing pages.
2. **Clear Day:** “A fresh start.” A window changes from muted to fresh light,
   followed by routine, deep and move-in cleaning options. “Come home to a clean
   slate” ends with “Request a clean”. The persistent label identifies a
   fictional cleaning brand.
3. **Form & Field:** “New colour. New feeling.” A paint roller and a stylized
   warm interior demonstrate a change of mood. “Love your space again” ends
   with “Plan your refresh”. The persistent label identifies a fictional
   painting brand.

## Reproduce or update

`tools/render-samples.py` contains the complete original animation source. It
requires Python with Pillow, fontTools and Brotli, plus ffmpeg with libx264.
These tools are for generating assets only; the website has no runtime package
dependencies. Run:

```sh
python3 tools/render-samples.py
```

The generator reads the existing Archivo font and its SIL OFL licence under
`assets/fonts/`. It creates temporary TTF files outside the checkout and renders
three videos and three posters under `videos/`. Re-rendering intentionally
replaces those generated files. Review them before committing.

Keep the existing filenames to replace samples on the homepage and Ad Videos
page. If the subject changes, update the page captions, descriptions and labels
as well. Avoid introducing unrelated trademarks, unlicensed media, fabricated
client claims, or unsupported numerical results.

## Verification and publishing

Decode each MP4 with `ffmpeg -v error -i videos/rielart-ad-01.mp4 -f null -` (and
repeat for 02 and 03). Check dimensions and duration with ffprobe. Test playback
on both site pages and confirm the video files are not fetched before play.
Run the repository's static audit and HTTP smoke checks after editing HTML.

Deployment depends on the repository's configured hosting pipeline; a local
file or commit alone does not establish that a video is live on rielart.com.
