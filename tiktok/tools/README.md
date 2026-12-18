# TikTok video tools (@seera.hr)

- `gen.py` — renders videos: HTML beats → PNG (Playwright) → mp4 per beat → concat + generated SFX (no music).
- `series_ep1-5.py` — the scripts for episodes 1–5 of «يوميات دوّار وظيفة»; copy it as a template for new videos.
- `series_ep22-35.py` — latest template (retention system: numbered hook, best item last, weekly code on the end card only; a beat can set "promise": None).
- `Cairo.ttf` — Cairo variable font (SIL OFL, see Cairo-OFL.txt).
- `state.json` — series episode counter.

Render: `CAIRO_FONT=$PWD/Cairo.ttf OUT_DIR=/tmp/out python3 -I gen.py my_script.py`
Hosting for Metricool: push the mp4 to branch `tiktok-series-dec`, then use
`https://raw.githubusercontent.com/YasserAlsaqabi/Cv/tiktok-series-dec/tiktok/<file>.mp4`.
