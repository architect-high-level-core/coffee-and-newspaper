# scripts/

Helper scripts (excluded from the Jekyll build). Run from the repo root.

## SEO / GEO data – run after adding or changing a post

```sh
pip install pyyaml pillow              # once
python3 scripts/seo_descriptions.py    # adds `description:` to posts that lack one
python3 scripts/build_seo_data.py      # rewrites _data/related.yml and _data/images.yml
git add _posts _data && git commit -m "Update SEO data"
```

* `seo_descriptions.py` – takes the post's own `excerpt` or first prose paragraph
  (markdown stripped, notes like "**How we checked:**" skipped) and cuts it to
  ~158 characters. It never overwrites an existing `description`. Better: write a
  1–2 sentence `description:` in the front matter yourself when creating a post.
* `build_seo_data.py` – related posts (shared tags/title words) and image sizes.

**Nothing breaks if you skip these steps** for a new post: the meta description
falls back to Jekyll's auto excerpt, "Related posts" falls back to the most recent
posts, and images without a size entry are simply rendered without width/height.

## Other

* `make_audio.py` – read-aloud audio generation with chapters (free edge-tts, local). **Daily command
  for every new post** (always with `--chapters`):

  ```sh
  /workspace/.venv-tts/bin/python scripts/make_audio.py --chapters _posts/<date>-<slug>.md
  # German audio, only for posts that have a German voice script:
  /workspace/.venv-tts/bin/python scripts/make_audio.py --chapters --lang de _posts/<date>-<slug>.md
  ```

  It speaks the post section by section, writes `audio:`, `audio_voice`, `audio_duration` and `audio_chapters:`
  (`{t: seconds, title: "..."}`) to the front matter and the MP3 to `assets/audio/`. Sections under 60 s are merged
  into the previous chapter and at most 10 chapters are kept. Default voice: **Andrew** (EN). `--voice` picks
  another one, `--force` regenerates an existing MP3 (re-running an English post keeps its recorded `audio_voice`
  unless `--voice` is given). Run one TTS job at a time (wait with
  `pgrep -f '/python.*scripts/make_audio[.]py|/edge-tts '`, never kill another job). Chapters feed the post player
  (ticks + collapsible list) and the homepage now-playing bar. Metric units and °C only in titles, descriptions and
  bodies. Check the spoken text first with `--text-only` (add `--chapters` for the sections).

  **Voice-text rules (all new coffee audio):**

  1. *The spoken text is only the pure article text.* Not spoken: the "Sources" section and "Original
     article(s):" / "Sources:" lines (also the list under a bare "Sources" label), all image captions and
     credits (alt text, `*Photo: …*`, `Image credit: …`, italic caption below an image, `<figcaption>`), footnotes,
     link-only lines (a line that consists only of links/URLs) and URLs. The script strips these automatically.
  2. *A closing sentence is added automatically* at the end: **"This brings us to the end of the article."**
     (German: **"Damit sind wir am Ende des Artikels angekommen."**). Do not write it into a voice script; if it is
     already the last sentence it is not added twice.
  3. *Voice script (optional, for long articles).* If a file named **`<slug>.voice-en.txt`** exists – `<slug>` is the post
     slug without the date, e.g. `my-post-slug.voice-en.txt` – in the handover folder
     `/workspace/blog-handover/posts-en/`, in `posts-en/voice/`, or after the post was moved, in
     `posts-en/published/` or `posts-en/published/voice/` (a file named like the handover .md, `<date>-<slug>.voice-en.txt`,
     is found too), then `make_audio.py` speaks **that text instead of the post body** automatically. The same works
     with an explicit `--script <file>`. The script is plain UTF-8 text, paragraphs separated by blank lines, spoken
     exactly as written: the article title is **not** added (start the script with the title or an intro sentence if
     you want one), and the same filters as above apply (Sources sections, captions, link-only lines are dropped, so
     a script may be a copy of the article with spoken-friendly edits).
  4. *Chapters in a script.* **Keep `## Heading` lines in the voice script** (a line starting with `## `): every such
     line starts a chapter, the heading is spoken and becomes the chapter title, text before the first `## ` line is the
     "Intro" chapter. Without `## ` lines the script falls back to the post's own H2 headings matched by text position
     (best word overlap, then proportional position), which is only a best effort.
  5. *German audio.* Only for long articles that have **`<slug>.voice-de.txt`** (same folders, or
     `--script <slug>.voice-de.txt`). `--lang de` writes `assets/audio/<slug>-de.mp3` with the edge-tts voice **Conrad**
     (`de-DE-ConradNeural`, pitch -5Hz, rate -10 %), its own chapters (from the `## ` lines of the German script; use
     German headings), and the front matter fields `audio_de`, `audio_de_voice`, `audio_de_duration` and
     `audio_de_chapters`. The English `audio*` fields are never touched. Without a German script the post is skipped.
     The post page then shows a second player "Auf Deutsch anhören" below the English one.

  ```sh
  # example: English audio from the post, then German audio from the handover script
  /workspace/.venv-tts/bin/python scripts/make_audio.py --chapters _posts/2026-12-11-my-post.md
  /workspace/.venv-tts/bin/python scripts/make_audio.py --chapters --lang de _posts/2026-12-11-my-post.md
  # check what would be spoken (no TTS, nothing written)
  python3 scripts/make_audio.py --text-only --chapters --lang de _posts/2026-12-11-my-post.md
  ```
* `test/make_audio_test.py` – tests for the spoken-text rules and the voice scripts
  (`python3 scripts/test/make_audio_test.py`).
* `test/search.test.js` – tests for the whole-word search (`node scripts/test/search.test.js`).

## What is generated automatically by Jekyll (no script needed)

`/sitemap.xml` (jekyll-sitemap), `/feed.xml` (jekyll-feed), `/robots.txt`,
`/llms.txt`, meta/Open Graph tags (`_includes/seo.html`) and JSON-LD
(`_includes/schema.html`). Search-engine verification codes go into
`_config.yml` (`google_site_verification:` / `bing_site_verification:`).
