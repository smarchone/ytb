#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["yt-dlp", "youtube-transcript-api"]
# ///
"""ytb: the deterministic half of channel feeds and insights.

Finds the ytb/ root from its own location (ytb/.agents/skills/ytb/scripts/), or pass --root.

  ytb.py add <channel-url> [--name NAME] [--about TEXT]   create ytb/<slug>/channel.md
  ytb.py new <slug> [--limit N]        list uploads not in seen.md (TSV: id, minutes, title)
  ytb.py fetch <slug> <id>...          write transcripts/<date>-<title>.md, mark fetched
  ytb.py skip <slug> <id> <reason>     mark a video skipped (never offered again)
  ytb.py pending <slug>                transcripts with no brief yet
  ytb.py render                        build ytb/docs/ (index + one page per channel)
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]   # ytb/ (scripts → skill → skills → .claude → ytb)


# ---------- small helpers ----------

def slugify(text: str, n: int = 60) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:n].rstrip("-") or "untitled"


def frontmatter(path: Path) -> dict[str, str]:
    """Flat `key: value` frontmatter. Enough for channel.md and briefs."""
    if not path.exists():
        return {}
    text = path.read_text()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    out: dict[str, str] = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line and not line.startswith(" "):
                k, v = line.split(":", 1)
                out[k.strip()] = v.strip().strip('"')
    return out


def body(path: Path) -> str:
    text = path.read_text()
    return re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)


def channel_dir(slug: str) -> Path:
    d = ROOT / slug
    if not (d / "channel.md").exists():
        sys.exit(f"no channel '{slug}': run `ytb.py add <url>` first (looked in {d})")
    return d


def seen_ids(d: Path) -> set[str]:
    p = d / "seen.md"
    if not p.exists():
        return set()
    return set(re.findall(r"^- ([\w-]{11}) ·", p.read_text(), re.M))


def mark_seen(d: Path, vid: str, status: str, title: str) -> None:
    p = d / "seen.md"
    if not p.exists():
        p.write_text("# Seen\nEvery video triaged for this channel. Written by ytb.py; one line each.\n\n")
    with p.open("a") as f:
        f.write(f"- {vid} · {status} · {dt.date.today().isoformat()} · {title}\n")


def ydl(opts: dict):
    from yt_dlp import YoutubeDL
    base = {"quiet": True, "no_warnings": True, "skip_download": True, "noprogress": True}
    return YoutubeDL({**base, **opts})


def ts(sec: float) -> str:
    sec = int(sec)
    h, m, s = sec // 3600, sec % 3600 // 60, sec % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


# ---------- commands ----------

def cmd_add(a) -> None:
    url = a.url.rstrip("/")
    url = re.sub(r"/(videos|streams|shorts|featured)$", "", url)
    with ydl({"extract_flat": "in_playlist", "playlistend": 1}) as y:
        info = y.extract_info(url + "/videos", download=False)
    name = a.name or info.get("channel") or info.get("uploader") or info.get("title")
    name = re.sub(r"\s*-\s*Videos$", "", name)
    slug = slugify(name, 40)
    d = ROOT / slug
    if (d / "channel.md").exists():
        print(f"exists\t{slug}\t{d}/channel.md")
        return
    for sub in ("transcripts", "briefs", "runs"):
        (d / sub).mkdir(parents=True, exist_ok=True)
    (d / "channel.md").write_text(
        f"---\nname: \"{name}\"\nslug: {slug}\nurl: {url}\nadded: {dt.date.today().isoformat()}\n"
        f"about: \"{a.about or ''}\"\n---\n# {name}\n\n{a.about or ''}\n"
    )
    gi = ROOT / ".gitignore"
    if not gi.exists():
        gi.write_text("# Transcripts are the creators' words: kept local, never published.\n*/transcripts/\n.DS_Store\n")
    print(f"added\t{slug}\t{d}/channel.md")


def cmd_new(a) -> None:
    d = channel_dir(a.slug)
    url = frontmatter(d / "channel.md")["url"]
    seen = seen_ids(d)
    with ydl({"extract_flat": "in_playlist", "playlistend": a.limit}) as y:
        info = y.extract_info(url + "/videos", download=False)
    rows = 0
    for e in info.get("entries") or []:
        vid = e.get("id")
        if not vid or vid in seen:
            continue
        mins = round((e.get("duration") or 0) / 60)
        print(f"{vid}\t{mins}\t{e.get('title', '')}")
        rows += 1
    print(f"# {rows} unseen of the latest {a.limit} uploads", file=sys.stderr)


def fetch_transcript(vid: str):
    from youtube_transcript_api import YouTubeTranscriptApi
    api = YouTubeTranscriptApi()
    last = None
    for attempt in range(3):
        try:
            tl = api.list(vid)
            try:
                t = tl.find_manually_created_transcript(["en", "en-US", "en-GB"])
            except Exception:
                t = tl.find_transcript(["en", "en-US", "en-GB", "en-orig"])
            got = t.fetch()
            return [(s.start, s.text) for s in got], ("auto" if t.is_generated else "manual")
        except Exception as e:  # rate limits are transient; anything else falls through after retries
            last = e
            time.sleep(4 * (attempt + 1))
    raise RuntimeError(f"no transcript for {vid}: {type(last).__name__}: {str(last).splitlines()[0] if str(last) else ''}")


def paragraphs(snips, every: float = 45.0) -> str:
    out, cur, start = [], [], None
    for s, text in snips:
        text = re.sub(r"\s+", " ", text.replace("\n", " ")).strip()
        if not text or text in ("[Music]", "[Applause]"):
            continue
        if start is None:
            start = s
        cur.append(text)
        if s - start >= every and re.search(r"[.?!]$", text):
            out.append(f"[{ts(start)}] " + " ".join(cur))
            cur, start = [], None
    if cur:
        out.append(f"[{ts(start or 0)}] " + " ".join(cur))
    return "\n\n".join(out)


def cmd_fetch(a) -> None:
    d = channel_dir(a.slug)
    seen = seen_ids(d)
    for vid in a.ids:
        if vid in seen and not a.force:
            print(f"seen\t{vid}")
            continue
        try:
            with ydl({}) as y:
                info = y.extract_info(f"https://www.youtube.com/watch?v={vid}", download=False)
            snips, kind = fetch_transcript(vid)
        except Exception as e:
            print(f"fail\t{vid}\t{e}")
            continue
        up = info.get("upload_date") or dt.date.today().strftime("%Y%m%d")
        date = f"{up[:4]}-{up[4:6]}-{up[6:]}"
        title = info.get("title", vid)
        path = d / "transcripts" / f"{date}-{slugify(title)}.md"
        desc = (info.get("description") or "").strip()
        text = paragraphs(snips)
        if len(text) and not re.search(r"[.?!]", text[:2000]):  # unpunctuated: break on time alone
            text = paragraphs([(s, t + ".") for s, t in snips], every=60)
        path.write_text(
            "---\n"
            f"type: transcript\nvideo: {vid}\nurl: https://youtu.be/{vid}\n"
            f"title: \"{title.replace(chr(34), chr(39))}\"\n"
            f"channel: \"{info.get('channel', '')}\"\npublished: {date}\n"
            f"minutes: {round((info.get('duration') or 0) / 60)}\ncaptions: {kind}\n"
            f"words: {sum(len(t.split()) for _, t in snips)}\n---\n"
            f"# {title}\n\n## Description\n\n{desc}\n\n## Transcript\n\n{text}\n"
        )
        mark_seen(d, vid, "fetched", title)
        print(f"ok\t{vid}\t{path}")
        time.sleep(1.5)


def cmd_skip(a) -> None:
    d = channel_dir(a.slug)
    if a.id in seen_ids(d):
        print(f"seen\t{a.id}")
        return
    mark_seen(d, a.id, f"skip: {a.reason}", a.title or "")
    print(f"skipped\t{a.id}")


def cmd_pending(a) -> None:
    d = channel_dir(a.slug)
    briefs = {p.name for p in (d / "briefs").glob("*.md")}
    for t in sorted((d / "transcripts").glob("*.md")):
        if t.name not in briefs:
            print(t)


# ---------- render: parse feed.md / insights.md into entries, lay them out for scanning ----------

CSS = """
:root{--bg:#fbfaf7;--card:#fff;--surf:#f2efe8;--line:#e7e4dc;--fg:#3f3d38;--dim:#5c5952;--faint:#8f8b81;--head:#33312c;
--accent:#3d4fd6;--accent-soft:#eef0fd;--new:#1f7a4d;--new-soft:#e6f4ec;--warn:#a2620b;--warn-soft:#fbf1e1;
--mono:ui-monospace,"SF Mono",Menlo,Consolas,monospace;--sans:ui-sans-serif,-apple-system,BlinkMacSystemFont,"Segoe UI",Inter,sans-serif;color-scheme:light dark}
@media (prefers-color-scheme:dark){:root{--bg:#0f1013;--card:#16171c;--surf:#181a20;--line:#262830;--fg:#b8bbc3;--dim:#a2a6af;--faint:#767b86;
--head:#c8cbd2;--accent:#8e99e0;--accent-soft:#1c1f33;--new:#6fd3a0;--new-soft:#15281f;--warn:#e9b46a;--warn-soft:#2b2214}}
*{box-sizing:border-box}html,body{background:var(--bg);color:var(--fg);margin:0;height:100%;scrollbar-width:none}html::-webkit-scrollbar,body::-webkit-scrollbar{display:none}html{zoom:.88}@media (max-width:560px){html{zoom:.96}}
body{font:15.5px/1.6 var(--sans);-webkit-font-smoothing:antialiased}
main{max-width:720px;margin:0 auto;padding:40px 20px 96px}
a{color:var(--accent);text-decoration:none}
a:focus-visible,summary:focus-visible,button:focus-visible{outline:2px solid var(--accent);outline-offset:2px;border-radius:4px}
@keyframes ins-in{from{opacity:0;transform:translateY(-3px)}to{opacity:1;transform:none}}
h1{color:var(--head);font-size:30px;line-height:1.2;margin:8px 0 10px;letter-spacing:-.015em}
h1.brand{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin:8px 0 14px}.brand .logo{flex:none}.brand .wm{font-size:30px;font-weight:750;letter-spacing:-.02em}.brand .tag-line{font:500 14px var(--mono);color:var(--faint);letter-spacing:0;margin-top:6px}
.lede{font-size:19px;line-height:1.5;color:var(--head);margin:0 0 10px;max-width:62ch}
header.ch{padding-bottom:18px;border-bottom:1px solid var(--line);margin-bottom:0}
header.ch h1{font-size:22px;margin:0 0 4px;display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 14px}
header.ch h1 .stats{font-weight:400;letter-spacing:0}header.ch .home{display:inline-flex;align-self:center;margin-right:-2px}header.ch .home:hover{filter:brightness(1.1)}
header.ch h1 a.yt{color:var(--head)}header.ch h1 a.yt:hover{text-decoration:none;color:var(--accent)}
header.ch .ext{font-size:14px;font-weight:400;color:var(--faint);margin-left:5px;vertical-align:2px}
header.ch h1 a.yt:hover .ext{color:var(--accent)}
header.ch .back{margin-left:auto;font:400 13px var(--mono);color:var(--dim)}header.ch .back:hover{color:var(--head)}
header.ch .lede{font-size:15px;line-height:1.5;color:var(--dim);margin:0;max-width:78ch}
.stats{font:13px var(--mono);color:var(--faint);margin:0}
.tag{display:inline-block;font:600 11px/1.9 var(--mono);text-transform:uppercase;letter-spacing:.05em;padding:0 7px;border-radius:5px;margin-right:8px;vertical-align:1px;background:var(--accent-soft);color:var(--accent)}
.tag.new{background:var(--new-soft);color:var(--new)}.tag.tension{background:var(--warn-soft);color:var(--warn)}
.dim{color:var(--faint)}
.day{font:600 11.5px var(--mono);color:var(--faint);text-transform:uppercase;letter-spacing:.08em;margin:22px 0 2px}
.vopen{padding:16px 0;border-bottom:1px solid var(--line)}
.vopen:first-of-type{padding-top:6px}
.dayitems .vopen:last-child{border-bottom:0}
.vopen .top{display:grid;grid-template-columns:112px 1fr;gap:0 16px;align-items:center}
.vopen .main{min-width:0}
.vopen h3{font-size:16.5px;line-height:1.35;margin:0;color:var(--fg);font-weight:550;letter-spacing:-.01em}
.vopen h3 a{color:inherit}.vopen h3 a:hover{color:var(--head)}
.vopen .body{margin-top:10px;padding-left:128px}
@media (max-width:740px){.vopen .body{padding-left:0}}
main b{font-weight:550}
.bnav{display:flex;align-items:center;justify-content:space-between;gap:12px;font:13px var(--mono);color:var(--dim);margin-bottom:24px;padding-bottom:14px;border-bottom:1px solid var(--line)}
.bnav a{color:var(--dim)}.bnav a:hover{color:var(--head);text-decoration:none}.bnav a.ytb{color:var(--accent)}
.bhead{display:grid;grid-template-columns:1fr 210px;gap:16px 24px;align-items:center;margin:0 0 22px}
.bhead .bh-main{min-width:0}
.bhead .vtitle{font:500 13px var(--mono);color:var(--faint);margin:0 0 6px}
.bhead h1{font-size:25px;line-height:1.25;margin:0 0 10px;letter-spacing:-.02em}
.bhead .bmeta{font:13px var(--mono);color:var(--faint);margin:0}
.bhead .thumb{border-radius:9px}
@media (max-width:600px){.bhead{grid-template-columns:1fr;gap:14px}.bhead .thumb{max-width:280px}}
.bpitch{font-size:16.5px;line-height:1.65;color:var(--dim);margin:0 0 28px;padding-bottom:24px;border-bottom:1px solid var(--line)}
.bpitch .lead{color:var(--head)}
.bhead .vtitle{font:500 13.5px var(--sans)}
.bins{display:flex;flex-wrap:wrap;gap:6px 8px;align-items:baseline;font-size:14px;color:var(--dim);margin:0}
.bins a{background:var(--accent-soft);padding:2px 9px;border-radius:6px}
.bpn{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:44px 0 0;padding-top:18px;border-top:1px solid var(--line)}
.bpn a{display:block;color:var(--dim);font-size:14.5px;line-height:1.45}.bpn a:hover{color:var(--head);text-decoration:none}
.bpn small{display:block;font:12px var(--mono);color:var(--faint);margin-bottom:4px}
.bpn .nx{text-align:right;grid-column:2}
.latest{margin:56px 0 0}.latest h2{font:600 12px var(--mono);color:var(--faint);text-transform:uppercase;letter-spacing:.08em;margin:0 0 6px}
.latest a.row{display:grid;grid-template-columns:96px 1fr;gap:14px;align-items:center;padding:10px 0;border-bottom:1px solid var(--line);color:var(--fg)}
.latest a.row:hover{text-decoration:none}.latest a.row:hover .f{color:var(--head)}
.latest .f{font-size:14.5px;line-height:1.4;font-weight:550}.latest .m{font-size:12.5px;color:var(--faint);margin-top:2px}
.bsec{margin:28px 0 0}
.bsec h2{font:600 12px var(--mono);color:var(--faint);text-transform:uppercase;letter-spacing:.08em;margin:0 0 12px}
ol.claims{padding-left:22px;margin:0}
ol.claims>li{margin:0 0 14px;color:var(--dim);font-size:15px;line-height:1.6;padding-left:4px}
ol.claims>li b{color:var(--head);font-weight:600}
ol.claims>li .t{margin-left:6px}
ol.claims blockquote{margin:8px 0 2px;padding:6px 14px;border-left:2px solid var(--line);color:var(--fg);font-style:italic;font-size:14.5px}
pre.flow{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 16px;overflow-x:auto;font:13px/1.55 var(--mono);color:var(--fg);margin:0 0 12px}
.bnote{font-size:14.5px;line-height:1.6;color:var(--dim);margin:6px 0}
.bnote b{color:var(--head);font-weight:600}
.thumb{display:block;border-radius:6px;overflow:hidden;background:var(--line);aspect-ratio:16/9;position:relative}
.thumb img{width:100%;height:100%;object-fit:cover;display:block}
.thumb .len{position:absolute;right:4px;bottom:4px;font:600 10px var(--mono);background:rgba(0,0,0,.78);color:#fff;padding:1px 4px;border-radius:3px}
.by{font-size:13px;color:var(--faint);margin:3px 0 0}
.pitch{margin:0;max-width:66ch;line-height:1.65;color:var(--dim)}.pitch b{color:var(--head);font-weight:600}
ul.fpts{list-style:none;padding:0;margin:0;max-width:68ch}
ul.fpts li{position:relative;padding:3px 0 3px 16px;color:var(--dim);font-size:14.5px;line-height:1.6}
ul.fpts li::before{content:"•";position:absolute;left:0;color:var(--faint)}
ul.fpts li b{color:var(--fg);font-weight:600}
ul.fpts li.act{color:var(--fg)}
ul.fpts li.ten{color:var(--dim)}ul.fpts li.ten b{color:var(--dim);font-weight:600}
ul.points{list-style:none;padding:0;margin:0}
ul.points li{display:flex;gap:12px;align-items:baseline;padding:5px 0;color:var(--dim);font-size:14.5px;line-height:1.5}
ul.points li span{flex:1}
.t{flex:none;font:11.5px var(--mono);color:var(--accent);background:var(--accent-soft);padding:1px 6px;border-radius:4px;white-space:nowrap}
.t:hover{text-decoration:none;filter:brightness(1.1)}
.changes{font-size:14px;color:var(--dim);margin:10px 0 0}
.who{color:var(--head);font-weight:600}
.see{font-size:13px;color:var(--faint);margin:8px 0 0}
details.loose{margin-top:20px}details.loose summary{cursor:pointer;color:var(--dim);font-size:13.5px}
.empty{color:var(--faint)}
.only{display:flex;gap:10px;align-items:center;justify-content:space-between;margin:0 0 8px;padding:8px 12px;border-radius:8px;background:var(--accent-soft);font-size:13.5px;color:var(--dim)}
.only b{color:var(--head);font-weight:600}.only button{all:unset;cursor:pointer;font:12px var(--mono);color:var(--accent);white-space:nowrap}
.hide{display:none!important}
.pitch .lede{color:var(--dim);margin:0 0 14px}.pitch .lede b{color:var(--head);font-weight:650}
.chans{margin:44px 0 0}.chans h2{font:600 12px var(--mono);color:var(--faint);text-transform:uppercase;letter-spacing:.08em;margin:0 0 6px;padding-bottom:10px;border-bottom:1px solid var(--line)}
.chan{display:flex;align-items:baseline;gap:16px;padding:14px 4px;border-bottom:1px solid var(--line);color:var(--fg)}
.chan:hover{text-decoration:none}.chan:hover .name,.chan:hover .go{color:var(--accent)}
.chan .name{font-size:17px;font-weight:650;color:var(--head);white-space:nowrap}
.chan .stats{margin-left:auto;text-align:right}
.chan .go{color:var(--faint);transition:transform .15s,color .15s}.chan:hover .go{transform:translateX(3px)}
@media (max-width:560px){.chan{flex-wrap:wrap;gap:2px 12px}.chan .stats{margin-left:0;order:3;flex-basis:100%;text-align:left}.chan .go{margin-left:auto}}
.ghb{margin-left:auto;display:inline-flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:10px;border:1px solid var(--line);color:var(--fg);transition:color .15s,border-color .15s,background .15s}
.ghb:hover{color:var(--accent);border-color:var(--accent);background:var(--accent-soft);text-decoration:none}
footer{position:fixed;left:0;right:0;bottom:0;z-index:5;margin:0;padding:9px 20px;text-align:center;font:12px var(--mono);color:var(--faint);background:var(--bg);border-top:1px solid var(--line)}
footer .heart{color:#d9534f;margin:0 2px}footer a.gh{color:var(--faint);margin-left:8px;display:inline-flex;align-items:center;gap:5px;vertical-align:-2px}footer a.gh:hover{text-decoration:none}footer a.gh:hover{color:var(--head)}
@media (max-width:740px){
  header.ch .back{display:none}header.ch .bt{display:none}header.ch h1 .stats{flex-basis:100%}
  .vopen .top{grid-template-columns:88px 1fr;gap:0 12px}
  .vopen h3{font-size:15.5px}
  h1{font-size:25px}.lede{font-size:17px}
  ul.points li{display:block}ul.points li span{display:inline}.t{margin-left:6px;font-size:11px}
}
main.wiki-page{max-width:1160px;padding-top:28px}
.wiki{display:grid;grid-template-columns:250px minmax(0,1fr);gap:0 56px;margin-top:24px;align-items:start}
main.wiki-page:has(.wiki.has-b){max-width:1600px}
.wiki.has-b{grid-template-columns:250px minmax(0,1fr) 24px var(--bw,minmax(0,1fr));gap:0 12px}
.wiki.has-b .pane{margin-left:28px}
.split{display:none}
.wiki.has-b .split{display:block;position:sticky;top:20px;height:calc(100vh - 80px);cursor:col-resize;touch-action:none}
.split::before{content:'';position:absolute;left:11px;top:0;bottom:0;width:1px;background:var(--line);transition:background .15s,width .15s}
.split:hover::before,.wiki.drag .split::before{background:var(--accent);width:3px;left:10px}
.wiki.drag{user-select:none;cursor:col-resize}
.side{display:none}
.wiki.has-b .side{display:block;position:sticky;top:20px;max-height:calc(100vh - 80px);overflow-y:auto;scrollbar-width:none}
.side::-webkit-scrollbar{display:none}
.bview{display:none}.bview.on{display:block;animation:ins-in .15s ease}.bload{color:var(--faint);font-size:14px}
.side .bhead{grid-template-columns:1fr 160px}.side .bhead h1{font-size:23px}.side .bnav{position:sticky;top:0;background:var(--bg);z-index:1;padding-top:2px}
.bnav a.bclose{color:var(--dim)}
.bnav .bact{display:flex;gap:18px;align-items:center}
.rc a.row.cur{background:var(--accent-soft);box-shadow:-8px 0 0 var(--accent-soft),8px 0 0 var(--accent-soft)}.rc a.row.cur .f{color:var(--accent)}
@media (max-width:1180px){.wiki.has-b{grid-template-columns:250px minmax(0,1fr)}.wiki.has-b .pane,.wiki.has-b .split{display:none}
  .wiki.has-b .side{position:static;max-height:none;overflow:visible;padding:0;border:0}}
details.toc{position:sticky;top:20px;max-height:calc(100vh - 90px);overflow-y:auto;scrollbar-width:none}
details.toc::-webkit-scrollbar{display:none}
details.toc>summary{display:none}
.tree{font-size:13.5px;line-height:1.4}
.tree a{display:block;color:var(--dim);padding:5px 10px;border-radius:7px}
.tree a:hover{text-decoration:none;color:var(--head);background:var(--surf)}
.tree a.on{color:var(--accent);background:var(--accent-soft)}
.tree a span{font:11.5px var(--mono);color:var(--faint);margin-left:6px}
.tree .tn-home{font-weight:550;color:var(--fg);margin-bottom:10px}
.tree .tn-home span{margin-left:8px;font-weight:400}
.tn-topic{margin:0 0 12px}
.tree .tn-t{font:600 11.5px var(--mono);text-transform:uppercase;letter-spacing:.07em;color:var(--faint);display:flex;justify-content:space-between;gap:8px;white-space:nowrap}
.tree .tn-t .tn-n{overflow:hidden;text-overflow:ellipsis}
.tree .tn-t span{margin:0}.tree .tn-t span:last-child{flex:none}
.tree ul{list-style:none;margin:2px 0 0;padding:0 0 0 10px;border-left:1px solid var(--line);margin-left:10px}
.tree ul a{padding:4px 10px}
.view{display:none;max-width:70ch;animation:ins-in .15s ease}.view.on{display:block}
.vh{font-size:26px;line-height:1.25;letter-spacing:-.02em;margin:0 0 14px}
.vsub{color:var(--faint);font-size:14px;margin:-6px 0 20px}
.crumb{font:12.5px var(--mono);color:var(--faint);margin:0 0 8px}.crumb a{color:var(--faint)}.crumb a:hover{color:var(--accent)}
.why{font-size:16.5px;line-height:1.7;color:var(--fg);margin:0 0 18px}
.take{background:var(--accent-soft);border-radius:10px;padding:12px 16px;color:var(--head);font-size:15px;line-height:1.6;margin:0 0 8px}
.take b{display:block;font:600 11px var(--mono);text-transform:uppercase;letter-spacing:.08em;color:var(--accent);margin-bottom:2px}
.asec{margin:30px 0 0}
.asec h2{font:600 12px var(--mono);color:var(--faint);text-transform:uppercase;letter-spacing:.08em;margin:0 0 10px}
ul.evl{list-style:none;margin:0;padding:0}
ul.evl li{position:relative;padding:5px 0 5px 16px;font-size:15px;line-height:1.55;color:var(--fg)}
ul.evl li::before{content:'';position:absolute;left:2px;top:14px;width:5px;height:5px;border-radius:50%;background:var(--faint)}
ul.evl li.ten{color:var(--dim)}ul.evl li.ten::before{background:var(--warn)}ul.evl li.ten b{color:var(--warn);font-weight:600;margin-right:2px}
.asec.rc{margin:34px 0 0}
ul.evl a.eb{color:var(--faint);margin-left:2px}ul.evl a.eb:hover,ul.evl a.eb.cur{color:var(--accent);text-decoration:none}
ul.tlist{list-style:none;padding:0;margin:0}
ul.tlist li{padding:18px 0;border-bottom:1px solid var(--line)}ul.tlist li>a.th{font-size:17px;font-weight:600;color:var(--head)}ul.tlist li>a.th:hover{color:var(--accent);text-decoration:none}
ul.tlist .stats{font:12px var(--mono);color:var(--faint);margin:3px 0 0}ul.tlist .stats .tw{color:var(--warn)}
ul.tlist p{margin:8px 0 0;color:var(--dim);font-size:14.5px;line-height:1.6}
ul.tlist .tk{color:var(--fg)}
.rc{margin:0 0 30px}.rc .day{margin:0 0 6px}
.rc .changes{margin:0 0 8px}.rc .changes li{gap:0}.rc .changes .tag{flex:none;width:70px;text-align:center}.rc .changes li a{flex:none;margin-right:5px}
.rc a.row{display:grid;grid-template-columns:96px 1fr;gap:14px;align-items:center;padding:10px 0;border-bottom:1px solid var(--line);color:var(--fg)}
.rc a.row:hover{text-decoration:none}.rc a.row:hover .f{color:var(--head)}
.rc .f{font-size:15px;line-height:1.4;font-weight:550}.rc .m{font-size:12.5px;color:var(--faint);margin-top:2px}
@media (max-width:860px){
  .wiki,.wiki.has-b{grid-template-columns:1fr;margin-top:16px}
  details.toc{position:static;max-height:none;border:1px solid var(--line);border-radius:10px;padding:4px 8px;margin-bottom:22px}
  details.toc>summary{display:block;cursor:pointer;font:600 12px var(--mono);text-transform:uppercase;letter-spacing:.08em;color:var(--dim);padding:8px 4px}
  details.toc[open]>summary{margin-bottom:6px}
  .vh{font-size:23px}
}
"""

LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
TSTAMP = re.compile(r"@?(\d+(?::\d\d){1,2})")


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def inline(s: str) -> str:
    """Escape, then re-allow links, **bold**, _em_ and `code`. Wikilinks become their label."""
    s = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", s)
    s = re.sub(r"\[\[([^\]]+)\]\]", lambda m: Path(m.group(1)).name, s)
    links: list[str] = []

    def keep(m):
        links.append(f"<a href='{esc(m.group(2))}' target=_blank rel=noopener>{esc(m.group(1))}</a>")
        return f"\x00{len(links) - 1}\x00"
    s = esc(LINK.sub(keep, s))
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<!\w)_(.+?)_(?!\w)", r"<em>\1</em>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return re.sub(r"\x00(\d+)\x00", lambda m: links[int(m.group(1))], s)


def stamp(line: str) -> tuple[str, str, str]:
    """Split '<text> [<who> @m:ss](url)' into (text, who, chip-html). No trailing link: chip is ''."""
    m = re.search(r"\s*\[([^\]]*)\]\((https?://[^)\s]+)\)\s*$", line)
    if not m:
        return line, "", ""
    label, url = m.group(1), m.group(2)
    tm = TSTAMP.search(label)
    who = TSTAMP.sub("", label).strip()
    chip = f"<a class=t href='{esc(url)}' target=_blank rel=noopener>▶ {esc(tm.group(1)) if tm else 'watch'}</a>"
    return line[:m.start()].rstrip(" ·—-"), who, chip


def vid_of(url: str) -> str:
    m = re.search(r"(?:youtu\.be/|v=)([\w-]{11})", url or "")
    return m.group(1) if m else ""


def thumb(vid: str, url: str, length: str = "", cls: str = "thumb") -> str:
    if not vid:
        return ""
    ln = ""  # length lives in the meta line; a badge covers the thumbnail's own text
    return (f"<a class={cls} href='{esc(url)}' target=_blank rel=noopener tabindex=-1 aria-hidden=true>"
            f"<img loading=lazy alt='' src='https://i.ytimg.com/vi/{vid}/mqdefault.jpg'>{ln}</a>")


def load_briefs(d: Path) -> dict[str, dict]:
    """video id → {published, insights[]} from each brief's frontmatter."""
    import json
    out = {}
    for b in (d / "briefs").glob("*.md"):
        fm = frontmatter(b)
        try:
            ins = json.loads(fm.get("insights", "[]")) if fm.get("insights") else []
        except ValueError:
            ins = []
        if fm.get("video"):
            out[fm["video"]] = {"published": fm.get("published", ""), "insights": ins, "path": b, "fm": fm}
    return out


def lead_sentence(p: str) -> str:
    """Bold the pitch's first sentence: the scan path is title → first sentence."""
    m = re.match(r"(.+?[.!?])(\s+.*)?$", p, re.S)
    if not m:
        return inline(p)
    return f"<b>{inline(m.group(1))}</b>{inline(m.group(2) or '')}"


def pitch_html(p: str) -> str:
    """Brief pitch: the first sentence a shade brighter, so the paragraph has a way in."""
    m = re.match(r"(.+?[.!?])(\s+.*)?$", p, re.S)
    if not m:
        return inline(p)
    return f"<span class=lead>{inline(m.group(1))}</span>{inline(m.group(2) or '')}"


def dots(n: int, top: int = 5) -> str:
    n = min(n, top)
    return f"<span class=dots aria-hidden=true>{'●' * n}<i>{'●' * (top - n)}</i></span>"


def nice_date(s: str) -> str:
    try:
        d = dt.date.fromisoformat(s.strip()[:10])
        return d.strftime("%b %-d")
    except ValueError:
        return s


def parse_feed(text: str) -> list[dict]:
    days, day, item = [], None, None
    for raw in re.sub(r"\A# .*\n", "", text.lstrip()).splitlines():
        line = raw.rstrip()
        if line.startswith("## "):
            day = {"head": line[3:].strip(), "items": [], "changes": ""}
            days.append(day); item = None
        elif day is None:
            continue
        elif line.startswith("### "):
            item = {"head": line[4:].strip(), "pitch": "", "points": []}
            day["items"].append(item)
        elif line.startswith("**Insights:**"):
            day["changes"] = line.split("**Insights:**", 1)[1].strip(); item = None
        elif day["changes"] and line and not line.startswith(("- ", "#")):
            day["changes"] += " " + line.strip()
        elif item is not None and line.startswith("- "):
            item["points"].append(line[2:])
        elif item is not None and line.strip():  # the pitch: a multi-line paragraph
            item["pitch"] = (item["pitch"] + " " + line.strip()).strip()
    return days


def parse_changes(s: str) -> list[tuple[str, str]]:
    """'new › X (2 talks) · joined › Y' → [('new','X (2 talks)'), ('joined','Y')]."""
    out = []
    for part in re.split(r"\s+·\s+(?=\w+\s+›)", s):
        m = re.match(r"(\w+)\s+›\s+(.+)", part.strip())
        if m:
            out.append((m.group(1).lower(), m.group(2).strip()))
    return out


def parse_insights(text: str) -> dict:
    text = re.sub(r"\A# .*\n", "", text.lstrip())
    m = re.search(r"^stance:\s*(.+)$", text, re.M)
    res = {"stance": m.group(1).strip() if m else "", "themes": [], "loose": []}
    theme = ins = None
    for raw in text.splitlines():
        line = raw.rstrip()
        if line.startswith("## "):
            name = line[3:].strip()
            theme = None if name.lower() == "unthreaded" else {"name": name, "items": []}
            if theme:
                res["themes"].append(theme)
            ins = None
        elif line.startswith("### ") and theme is not None:
            ins = {"head": line[4:].strip(), "meta": {}, "why": [], "talks": [], "tension": [], "see": [], "sowhat": ""}
            theme["items"].append(ins)
        elif theme is None and line.startswith("- "):
            res["loose"].append(line[2:])
        elif ins is None or not line.strip() or line.startswith("stance:"):
            continue
        elif re.match(r"(new|joined|merged|split|renamed):", line):
            for kv in line.split("·"):
                if ":" in kv:
                    k, v = kv.split(":", 1)
                    ins["meta"][k.strip()] = v.strip()
        elif line.startswith("tension:"):
            ins["tension"].append(line.split(":", 1)[1].strip())
        elif line.startswith("see:"):
            ins["see"].append(line.split(":", 1)[1].strip())
        elif line.startswith("so what:"):
            ins["sowhat"] = line.split(":", 1)[1].strip()
        elif line.startswith("- "):
            ins["talks"].append(line[2:])
        else:
            ins["why"].append(line.strip())
    for t in res["themes"]:
        t["items"].sort(key=lambda i: -len(i["talks"]))
    res["themes"].sort(key=lambda t: -sum(len(i["talks"]) for i in t["items"]))
    return res


def anchor(s: str) -> str:
    return "i-" + slugify(s, 50)


def find_insight(label: str, ins: dict) -> dict | None:
    """Match a feed change ('Scaffolding built for … (2)') to its insight, by heading prefix."""
    core = re.sub(r"\s*\([^)]*\)\s*$", "", label).strip().lower()
    for t in ins["themes"]:
        for i in t["items"]:
            h = i["head"].lower()
            if core and (h.startswith(core) or core.startswith(h[:40])):
                return i
    return None


def render_changes(changes: list[tuple[str, str]], ins: dict) -> str:
    rows = []
    for kind, label in changes:
        i = find_insight(label, ins)
        if i:  # show the insight's full heading and live talk count, linked to its card
            n = len(i["talks"])
            txt = (f"<a href='#{anchor(i['head'])}'>{inline(i['head'])}</a>"
                   f" <span class=stats>· {n} talk{'s' if n != 1 else ''}</span>")
        else:
            txt = inline(label)
        cls = "new" if kind == "new" else "tension" if kind == "tension" else ""
        rows.append(f"<li><span class='tag {cls}'>{esc(kind)}</span>{txt}</li>")
    return "".join(rows)


def render_feed(days: list[dict], ins: dict, briefs: dict, slug: str = "") -> str:
    if not days:
        return "<p class=empty>No feed yet. Run <code>/ytb refresh</code>.</p>"
    heads = {i["head"]: i for t in ins["themes"] for i in t["items"]}
    theme_of = {i["head"]: slugify(t["name"], 40) for t in ins["themes"] for i in t["items"]}
    out = ["<div class='only hide'><span>Talks for <b></b></span><button type=button id=clr>✕ Show all</button></div>"]
    for day in days:
        parts = [p.strip() for p in day["head"].split("·")]
        parts = [nice_date(parts[0])] + [x for x in parts[1:] if not re.search(r"skipped|failed", x, re.I)]
        out.append(f"<div class=day>{esc(' · '.join(parts))}</div><div class=dayitems>")
        for it in day["items"]:
            m = re.match(r"\[(.+?)\]\((https?://[^)]+)\)\s*(?:·\s*(.+))?", it["head"])
            title, url, mins = (m.group(1), m.group(2), m.group(3) or "") if m else (it["head"], "", "")
            talk, _, who = title.partition(" — ")
            vid = vid_of(url)
            br = briefs.get(vid, {})
            brief_href = f"{slug}/{vid}.html" if (slug and vid and br.get("path")) else ""
            if brief_href:
                h = f"<a href='{esc(brief_href)}'>{esc(talk)}</a>"
            elif url:
                h = f"<a href='{esc(url)}' target=_blank rel=noopener>{esc(talk)}</a>"
            else:
                h = esc(talk)
            pub = nice_date(br.get("published", "")) if br.get("published") else ""
            length = re.sub(r"\s*min$", " min", mins.strip())
            by = " · ".join(x for x in (esc(who), esc(pub), esc(length)) if x)
            joins = [heads[x] for x in br.get("insights", []) if x in heads]
            th = " ".join(sorted({theme_of[i["head"]] for i in joins}))
            ia = " ".join(anchor(i["head"]) for i in joins)
            pts = ""
            if it["points"]:
                rows = []
                for pt in it["points"]:
                    txt, _, chip = stamp(pt)
                    rows.append(f"<li>{inline(txt)}{(' ' + chip) if chip else ''}</li>")
                pts = f"<ul class=fpts>{''.join(rows)}</ul>"
            out.append(f"<article class=vopen data-themes='{th}' data-ins='{ia}'><div class=top>"
                       + thumb(vid, url, length)
                       + f"<div class=main><h3>{h}</h3>" + (f"<div class=by>{by}</div>" if by else "") + "</div></div>"
                       + "<div class=body>" + (f"<p class=pitch>{lead_sentence(it['pitch'])}</p>" if it["pitch"] else "")
                       + pts + "</div></article>")
        if day["changes"] and not day["items"]:
            out.append(f"<ul class='points changes'>{render_changes(parse_changes(day['changes']), ins)}</ul>")
        out.append("</div>")
    return "".join(out)


def render_brief(path: Path, fm: dict, ch_slug: str, ch_name: str,
                 prev: tuple[str, str] | None = None, nxt: tuple[str, str] | None = None,
                 known: set[str] | None = None) -> str:
    """A brief's own page. The channel page loads its .bbody into the brief column on demand."""
    text = body(path).strip()
    lines = text.splitlines()
    finding = ""
    pitch = ""
    sections: list[tuple[str, list[str]]] = []
    cur_sec: tuple[str, list[str]] | None = None
    in_code = False
    for raw in lines:
        line = raw.rstrip()
        if line.startswith("```"):
            in_code = not in_code
            if cur_sec is not None:
                cur_sec[1].append(line)
            continue
        if in_code:
            if cur_sec is not None:
                cur_sec[1].append(raw.rstrip("\n"))
            continue
        if line.startswith("# ") and not finding:
            finding = line[2:].strip()
        elif line.startswith("## "):
            cur_sec = (line[3:].strip(), [])
            sections.append(cur_sec)
        elif cur_sec is not None:
            cur_sec[1].append(line)
        elif line.startswith("**Pitch:**"):
            pitch = line.split("**Pitch:**", 1)[1].strip()
        elif pitch and line.strip():
            pitch += " " + line.strip()

    url = fm.get("url", "")
    vid = fm.get("video", "") or vid_of(url)
    vtitle = fm.get("title", "").partition(" — ")[0]
    speaker = fm.get("speaker", "")
    pub = nice_date(fm.get("published", "")) if fm.get("published") else ""
    mins = f"{fm['minutes']} min" if fm.get("minutes") else ""
    bmeta = " · ".join(x for x in (esc(speaker), esc(pub), esc(mins)) if x)
    nav = (f"<nav class=bnav><a href='../{esc(ch_slug)}.html'>← {esc(ch_name)}</a><span class=bact>"
           + (f"<a class=ytb href='{esc(url)}' target=_blank rel=noopener>▶ Watch on YouTube ↗</a>" if url else "")
           + "</span></nav>")
    head = (f"<header class=bhead><div class=bh-main>"
            + (f"<div class=vtitle>{esc(vtitle)}</div>" if vtitle else "")
            + f"<h1>{inline(finding or vtitle)}</h1>"
            + (f"<div class=bmeta>{bmeta}</div>" if bmeta else "")
            + "</div>" + thumb(vid, url, mins)
            + "</header>"
            + (f"<p class=bpitch>{pitch_html(pitch)}</p>" if pitch else ""))

    sec_html = []
    for title, slines in sections:
        low = title.lower()
        if low in ("concepts", "how it works", "evidence"):
            continue
        inner = []
        if low == "claims":
            items: list[tuple[str, list[str]]] = []
            for ln in slines:
                s = ln.strip()
                if not s:
                    continue
                if re.match(r"^\d+\.\s+", s):
                    items.append((re.sub(r"^\d+\.\s+", "", s), []))
                elif s.startswith("> ") and items:
                    items[-1][1].append(s[2:].strip())
                elif items:
                    items[-1] = (items[-1][0] + " " + s, items[-1][1])
            lis = []
            for main_txt, quotes in items:
                txt, _, chip = stamp(main_txt)
                qs = "".join(f"<blockquote>{inline(q)}</blockquote>" for q in quotes)
                lis.append(f"<li>{inline(txt)}{chip}{qs}</li>")
            if lis:
                inner.append(f"<ol class=claims>{''.join(lis)}</ol>")
        elif low == "how it works":
            code_buf: list[str] = []
            in_c = False
            notes: list[str] = []
            for ln in slines:
                if ln.strip().startswith("```"):
                    if in_c:
                        inner.append(f"<pre class=flow>{esc(chr(10).join(code_buf))}</pre>")
                        code_buf = []
                    in_c = not in_c
                elif in_c:
                    code_buf.append(ln)
                elif ln.strip():
                    notes.append(ln.strip())
            for n in notes:
                n_html = re.sub(r"^(Trade-off:|Failure mode:)", r"<b>\1</b>", inline(n))
                inner.append(f"<p class=bnote>{n_html}</p>")
        else:
            bullets = []
            for ln in slines:
                s = ln.strip()
                if s.startswith("- "):
                    txt, _, chip = stamp(s[2:].strip())
                    if low == "takeaways":
                        txt = txt.replace("**", "")
                    bullets.append(f"<li>{inline(txt)}{(' ' + chip) if chip else ''}</li>")
                elif s and bullets:
                    bullets[-1] = bullets[-1][:-5] + " " + inline(s) + "</li>"
            if bullets:
                inner.append(f"<ul class=fpts>{''.join(bullets)}</ul>")
        if inner:
            sec_html.append(f"<section class=bsec><h2>{esc(title)}</h2>{''.join(inner)}</section>")
    import json
    try:
        feeds = [x for x in json.loads(fm.get("insights", "[]") or "[]") if not known or x in known]
    except ValueError:
        feeds = []
    if feeds:
        links = "".join(f"<a href='../{esc(ch_slug)}.html#{anchor(x)}'>{inline(x)}</a>" for x in feeds)
        sec_html.append(f"<section class=bsec><h2>Feeds into</h2><p class=bins>{links}</p></section>")
    pn = ""
    if prev or nxt:
        pn = "<nav class=bpn>"
        if prev:
            pn += f"<a href='{esc(prev[0])}.html'><small>← newer</small>{inline(prev[1])}</a>"
        if nxt:
            pn += f"<a class=nx href='{esc(nxt[0])}.html'><small>older →</small>{inline(nxt[1])}</a>"
        pn += "</nav>"
    inner = nav + f"<div class=bbody>{head}{''.join(sec_html)}</div>" + pn
    return page(finding or vtitle or ch_name, inner, wide=False, cls="brief", up="../", dated=False)


def tslug(name: str) -> str:
    return "t-" + slugify(name, 40)


def evidence(lines: list[str], kind: str, groups: dict, order: list) -> None:
    """Group an insight's evidence lines by talk: video id → [(kind, claim html, ▶ chip)]."""
    for line in lines:
        line = re.sub(r"^\d\d-\d\d\s*·\s*", "", line)
        txt, who, chip = stamp(line)
        m = re.search(r"\]\((https?://[^)\s]+)\)\s*$", line)
        key = vid_of(m.group(1)) if m else line
        if key not in groups:
            groups[key] = {"who": who, "claims": []}
            order.append(key)
        groups[key]["claims"].append((kind, inline(txt[:1].upper() + txt[1:]), chip))


def render_tree(ins: dict) -> str:
    rows = ["<a class=tn-home href='#overview' data-v=overview>Feed</a>"]
    for t in ins["themes"]:
        kids = "".join(f"<li><a href='#{anchor(i['head'])}' data-v='{anchor(i['head'])}'>{inline(i['head'])}</a></li>"
                       for i in t["items"])
        rows.append(f"<div class=tn-topic><a class=tn-t href='#{tslug(t['name'])}' data-v='{tslug(t['name'])}' title='{esc(t['name'])}'><span class=tn-n>{esc(t['name'])}</span>"
                    f"<span>{len(t['items'])}</span></a><ul>{kids}</ul></div>")
    if ins["loose"]:
        rows.append(f"<a class=tn-home href='#loose' data-v=loose>Not yet connected <span>{len(ins['loose'])}</span></a>")
    return f"<nav class=tree aria-label=Contents>{''.join(rows)}</nav>"


def render_overview(ins: dict, days: list[dict], briefs: dict, slug: str) -> str:
    out = ["<section class=view id=overview><h1 class=vh>Feed</h1>"]
    rows, seen = [], set()
    for day in days:
        for it in day["items"]:
            m = re.match(r"\[(.+?)\]\((https?://[^)]+)\)\s*(?:·\s*(.+))?", it["head"])
            title, url, mins = (m.group(1), m.group(2), m.group(3) or "") if m else (it["head"], "", "")
            talk, _, who = title.partition(" — ")
            vid = vid_of(url)
            if vid in seen:
                continue
            seen.add(vid)
            br = briefs.get(vid, {})
            href = f"#v-{vid}" if br.get("path") else url
            pub = nice_date(br.get("published", "")) if br.get("published") else ""
            length = re.sub(r"\s*min$", " min", mins.strip())
            by = " · ".join(esc(x) for x in (who, pub, length) if x)
            rows.append((br.get("published", ""), len(rows),
                         f"<a class=row href='{esc(href)}'{f' data-b=v-{vid}' if br.get('path') else ''}>{thumb(vid, '').replace('<a ', '<span ').replace('</a>', '</span>')}"
                         f"<div><div class=f>{esc(talk)}</div><div class=m>{by}</div></div></a>"))
    rows.sort(key=lambda r: (r[0], -r[1]), reverse=True)  # newest published first; ties keep feed order
    out.append(f"<div class=rc><div class=rows>{''.join(r[2] for r in rows)}</div></div>")
    return "".join(out) + "</section>"


def render_topic(t: dict, briefs: dict) -> str:
    """A topic: totals, then each insight with one paragraph: its why, ending on the takeaway."""
    rows, all_v = [], set()
    for i in t["items"]:
        vids = list(dict.fromkeys(v for v in (vid_of(LINK.search(x).group(2)) if LINK.search(x) else ""
                                               for x in i["talks"] + i["tension"]) if v))
        all_v.update(vids)
        n, nt = len(i["talks"]), len(i["tension"])
        why = " ".join(i["why"])
        rows.append(f"<li><a class=th href='#{anchor(i['head'])}'>{inline(i['head'])}</a>"
                    f"<div class=stats>{n} talk{'s' if n != 1 else ''}"
                    + (f" · <span class=tw>{nt} counterpoint{'s' if nt != 1 else ''}</span>" if nt else "") + "</div>"
                    + (f"<p class=why>{inline(why)}"
                       + (f" <span class=tk>{inline(i['sowhat'])}</span>" if i["sowhat"] else "") + "</p>"
                       if why or i["sowhat"] else "") + "</li>")
    ni = len(t["items"])
    sub = f"{ni} insight{'s' if ni != 1 else ''} · {len(all_v)} talk{'s' if len(all_v) != 1 else ''}"
    return (f"<section class=view id='{tslug(t['name'])}'><div class=crumb>Topic</div>"
            f"<h1 class=vh>{esc(t['name'])}</h1><p class=vsub>{sub}</p><ul class=tlist>{''.join(rows)}</ul></section>")


def render_article(t: dict, i: dict, briefs: dict, slug: str) -> str:
    why = " ".join(i["why"])
    n = len(i["talks"])
    groups: dict = {}
    order: list = []
    evidence(i["talks"], "for", groups, order)
    evidence(i["tension"], "ten", groups, order)
    extra = sorted((v for v, b in briefs.items() if i["head"] in b.get("insights", []) and v not in groups),
                   key=lambda v: (briefs[v]["published"], v), reverse=True)
    for v in extra:
        groups[v] = {"who": "", "claims": []}
        order.append(v)
    # Evidence: every claim, in the insight's order. Videos: the talks behind them, newest first.
    claims = []
    for k in order:
        br = briefs.get(k, {})
        link = (f"&nbsp;<a class=eb href='#v-{esc(k)}' data-b=v-{esc(k)} title='Brief: {esc(br['fm'].get('title', ''))}' aria-label='Open brief'>→</a>"
                if br.get("path") else "")
        for kind, c, _ in groups[k]["claims"]:
            claims.append(f"<li class='{'ten' if kind == 'ten' else ''}'>"
                          + ("<b>Counterpoint</b> " if kind == "ten" else "") + c + link + "</li>")
    vids = sorted((k for k in order if briefs.get(k, {}).get("path")),
                  key=lambda v: (briefs[v]["published"], v), reverse=True)
    rows = []
    for v in vids:
        fm = briefs[v]["fm"]
        talk = fm.get("title", "").partition(" — ")[0]
        mins = f"{fm['minutes']} min" if fm.get("minutes") else ""
        by = " · ".join(esc(x) for x in (fm.get("speaker", ""), nice_date(briefs[v]["published"]), mins) if x)
        rows.append(f"<a class=row href='#v-{esc(v)}' data-b=v-{esc(v)}>{thumb(v, '').replace('<a ', '<span ').replace('</a>', '</span>')}"
                    f"<div><div class=f>{esc(talk)}</div><div class=m>{by}</div></div></a>")
    see = "".join(f"<p class=see>See also: {inline(x)}</p>" for x in i["see"])
    return (f"<article class=view id='{anchor(i['head'])}'>"
            f"<div class=crumb><a href='#{tslug(t['name'])}'>{esc(t['name'])}</a> · {n} talk{'s' if n != 1 else ''}</div>"
            f"<h1 class=vh>{inline(i['head'])}</h1>"
            + (f"<p class=why>{inline(why)}</p>" if why else "")
            + (f"<div class=take><b>Takeaway</b>{inline(i['sowhat'])}</div>" if i["sowhat"] else "")
            + (f"<section class=asec><h2>Evidence · {len(claims)}</h2><ul class=evl>{''.join(claims)}</ul></section>" if claims else "")
            + (f"<section class='asec rc'><h2>Videos · {len(rows)}</h2><div class=rows>{''.join(rows)}</div></section>" if rows else "")
            + see
            + "</article>")


def render_loose(ins: dict) -> str:
    rows = []
    for line in ins["loose"]:
        line = re.sub(r"^\d\d-\d\d\s*·\s*", "", line)
        line, _, hint = line.partition(" — ")
        text, who, chip = stamp(line)
        rows.append(f"<li><span>{f'<span class=who>{esc(who)}</span> · ' if who else ''}{inline(text)}</span>{chip}</li>")
    return ("<section class=view id=loose><h1 class=vh>Not yet connected</h1>"
            "<p class=vsub>Ideas from one talk so far. They become insights when a second talk agrees.</p>"
            f"<ul class=points>{''.join(rows)}</ul></section>")


def render_wiki(ins: dict, days: list[dict], briefs: dict, slug: str) -> str:
    views = [render_overview(ins, days, briefs, slug)]
    for t in ins["themes"]:
        views.append(render_topic(t, briefs))
        views += [render_article(t, i, briefs, slug) for i in t["items"]]
    if ins["loose"]:
        views.append(render_loose(ins))
    return (f"<div class=wiki><details class=toc><summary>Contents</summary>{render_tree(ins)}</details>"
            f"<div class=pane>{''.join(views)}</div><div class=split role=separator aria-orientation=vertical aria-label='Resize brief' title='Drag to resize · double-click to reset'></div><aside class=side aria-label=Brief data-slug='{esc(slug)}'></aside></div>{WIKI_JS}")


WIKI_JS = """<script>
// Hash is '<view>' or '<view>~v-<video>': the middle column shows the view, the right one the brief.
var toc=document.querySelector('details.toc'),wiki=document.querySelector('.wiki'),side=document.querySelector('.side'),
wide=matchMedia('(min-width:861px)'),lastV='',lastB='';
function syncToc(){toc.open=wide.matches}
function parse(){var h=decodeURIComponent(location.hash.slice(1)).split('~'),a=h[0],b=h[1]||'';
if(a.indexOf('v-')===0){b=a;a=''}return[a||'overview',b]}
// A brief view is made on first open from the brief's own page (<slug>/<id>.html), then kept.
function brief(id){var b=document.getElementById(id);if(b)return b.classList.contains('bview')?b:null;
if(!/^v-[\\w-]{11}$/.test(id))return null;
var vid=id.slice(2),slug=side.dataset.slug,url=slug+'/'+vid+'.html';
b=document.createElement('article');b.className='bview';b.id=id;
b.innerHTML="<nav class=bnav><a class=bclose href='#' aria-label='Close brief'>✕ Close</a><span class=bact>"
+"<a class=btab href='"+url+"' target=_blank rel=noopener>Open in new tab ↗</a></span></nav><p class=bload>Loading…</p>";
side.appendChild(b);
fetch(url).then(function(r){if(!r.ok)throw r.status;return r.text()}).then(function(t){
var d=new DOMParser().parseFromString(t,'text/html').querySelector('.bbody');if(!d)throw 0;
d.querySelectorAll('a[href]').forEach(function(a){var h=a.getAttribute('href'),pre='../'+slug+'.html#';
if(h.indexOf(pre)===0)a.setAttribute('href','#'+h.slice(pre.length))});
b.querySelector('.bload').replaceWith(d)}).catch(function(){
b.querySelector('.bload').innerHTML="Couldn't load this brief. <a href='"+url+"' target=_blank rel=noopener>Open it in a new tab ↗</a>"});
return b}
function show(){var p=parse(),id=p[0],v=id&&document.getElementById(id);
if(!v||!v.classList.contains('view')){v=document.getElementById('overview');id='overview'}
var b=p[1]?brief(p[1]):null,bid=b?b.id:'';
document.querySelectorAll('.view').forEach(function(x){x.classList.toggle('on',x===v)});
document.querySelectorAll('.bview').forEach(function(x){x.classList.toggle('on',x===b)});
document.querySelectorAll('[data-b]').forEach(function(x){x.classList.toggle('cur',x.dataset.b===bid)});
document.querySelectorAll('.tree a').forEach(function(a){a.classList.toggle('on',a.dataset.v===id)});
wiki.classList.toggle('has-b',!!b);
if(!wide.matches)toc.open=false;
if(id!==lastV||(bid&&bid!==lastB&&getComputedStyle(side).position!=='sticky'))window.scrollTo(0,0);
if(bid!==lastB)side.scrollTop=0;
lastV=id;lastB=bid}
document.addEventListener('click',function(e){var a=e.target.closest('a[href^="#"]');if(!a||!wiki.contains(a))return;
var h=a.getAttribute('href').slice(1),cur=parse();
if(a.classList.contains('bclose')){e.preventDefault();location.hash=cur[0]}
else if(h.indexOf('v-')===0){e.preventDefault();location.hash=cur[0]+'~'+h}
else if(a.closest('.bview')){e.preventDefault();location.hash=h+'~'+cur[1]}
// Brief open and switching view: stay in three columns, showing the new view's first video (else keep the brief).
else if(cur[1]){var t=document.getElementById(h);if(!t||!t.classList.contains('view'))return;e.preventDefault();
var f=t.querySelector('a[href^="#v-"]');location.hash=h+'~'+(f?f.getAttribute('href').slice(1):cur[1])}});
// Drag the divider to size the brief column; the width is remembered, double-click resets it.
var split=document.querySelector('.split'),BW='ytb-bw';
function setBw(w){if(w)wiki.style.setProperty('--bw',w+'px');else wiki.style.removeProperty('--bw')}
try{setBw(+localStorage.getItem(BW)||0)}catch(e){}
split.addEventListener('pointerdown',function(e){e.preventDefault();split.setPointerCapture(e.pointerId);wiki.classList.add('drag')});
split.addEventListener('pointermove',function(e){if(!wiki.classList.contains('drag'))return;
var r=wiki.getBoundingClientRect(),z=r.width/wiki.offsetWidth||1,max=wiki.offsetWidth-250-28-24-36-320; // z: page zoom
setBw(Math.round(Math.max(320,Math.min(max,(r.right-e.clientX)/z-24))))}); // 24 = half the handle + gap
split.addEventListener('pointerup',function(){wiki.classList.remove('drag');
try{localStorage.setItem(BW,parseInt(wiki.style.getPropertyValue('--bw'))||'')}catch(e){}});
split.addEventListener('dblclick',function(){setBw(0);try{localStorage.removeItem(BW)}catch(e){}});
wide.addEventListener('change',syncToc);addEventListener('hashchange',show);syncToc();show();
</script>"""


def render_latest(latest: list[tuple], n: int = 6) -> str:
    rows = []
    for pub, slug, name, vid, finding, fm in sorted(latest, key=lambda r: (r[0], r[3]), reverse=True)[:n]:
        meta = " · ".join(x for x in (esc(name), esc(fm.get("speaker", "")), esc(nice_date(pub))) if x)
        rows.append(f"<a class=row href='{esc(slug)}/{vid}.html'>{thumb(vid, '', cls='thumb').replace('<a ', '<span ').replace('</a>', '</span>')}"
                    f"<div><div class=f>{inline(finding)}</div><div class=m>{meta}</div></div></a>")
    return f"<section class=latest><h2>Latest across channels</h2>{''.join(rows)}</section>" if rows else ""


REPO = "https://github.com/smarchone/ytb"
LOGO_SVG = ("<svg xmlns='http://www.w3.org/2000/svg' class='logo' viewBox='0 0 32 32' width='34' height='34' aria-hidden='true'>"
            "<rect width='32' height='32' rx='9' fill='{tile}'/>"
            "<path d='M11.5 8.6v14.8a1.2 1.2 0 0 0 1.8 1l11.6-7.4a1.2 1.2 0 0 0 0-2L13.3 7.6a1.2 1.2 0 0 0-1.8 1z' fill='{mark}'/>"
            "<path d='M9 13.1h17M9 18.9h17' stroke='{tile}' stroke-width='1.8'/></svg>")
LOGO = LOGO_SVG.format(tile="var(--accent)", mark="var(--bg)")              # inline: follows the page theme
FAVICON = LOGO_SVG.format(tile="#3d4fd6", mark="#fff").replace(" class='logo'", "").replace(" aria-hidden='true'", "")
GH_ICON = ("<svg viewBox='0 0 16 16' width=14 height=14 aria-hidden=true fill=currentColor><path d='M8 0C3.58 0 0 3.58 0 8c0 3.54 "
           "2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15"
           "-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31"
           "-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2"
           "-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 "
           "0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z'/></svg>")


def page(title: str, inner: str, wide: bool = False, cls: str = "", up: str = "", dated: bool = True) -> str:
    """One page. CSS is the shared docs/style.css (`up` reaches it from a subfolder). dated=False leaves
    the build date out, so a page whose content didn't change renders byte-identical."""
    cls = " ".join(c for c in ("wide" if wide else "", cls) if c)
    main = f"<main class='{cls}'>" if cls else "<main>"
    built = f"built {nice_date(dt.date.today().isoformat())} · " if dated else ""
    return ("<!doctype html><html lang=en><head><meta charset=utf-8>"
            "<meta name=viewport content='width=device-width,initial-scale=1'>"
            f"<title>{esc(title)}</title><link rel=icon type='image/svg+xml' href='{up}favicon.svg'><link rel=stylesheet href='{up}style.css'></head><body>{main}{inner}"
            f"<footer>{built}made with <span class=heart aria-label=love>♥</span>"
            f"<a class=gh href='{REPO}' target=_blank rel=noopener aria-label='Source on GitHub' title='Source on GitHub'>{GH_ICON}<span>smarchone/ytb</span></a>"
            "</footer></main></body></html>")


def cmd_render(a) -> None:
    docs = ROOT / "docs"
    docs.mkdir(parents=True, exist_ok=True)
    (docs / "style.css").write_text(CSS)
    (docs / "favicon.svg").write_text(FAVICON)
    (docs / ".nojekyll").write_text("")  # Pages' Jekyll drops files starting with "_", and video ids can
    cards = []
    latest: list[tuple] = []
    for ch in sorted(ROOT.glob("*/channel.md")):
        d, meta = ch.parent, frontmatter(ch)
        slug, name = d.name, meta.get("name", d.name)
        days = parse_feed(body(d / "feed.md")) if (d / "feed.md").exists() else []
        ins_path = d / "insights.md"
        ins = parse_insights(body(ins_path)) if ins_path.exists() else {"stance": "", "themes": [], "loose": []}
        briefs = load_briefs(d)
        n_vid = len(briefs)
        n_ins = sum(len(t["items"]) for t in ins["themes"])
        updated = nice_date(frontmatter(ins_path).get("updated", meta.get("added", ""))) if ins_path.exists() else ""
        lede = ins["stance"] or meta.get("about", "")
        stats = f"{n_ins} insights · {n_vid} videos" + (f" · updated {esc(updated)}" if updated else "")

        home = LOGO.replace("width='34' height='34'", "width='26' height='26'")
        head_html = (f"<header class=ch><h1><a class=home href='index.html' aria-label='YTB home' title='YTB home'>{home}</a><a class=yt href='{esc(meta.get('url', ''))}' target=_blank rel=noopener "
                     f"title='Open the channel on YouTube'>{esc(name)}<span class=ext aria-hidden=true>↗</span></a>"
                     f"{f'<span class=stats>updated {esc(updated)}</span>' if updated else ''}<a class=back href='index.html' aria-label='All channels'>←<span class=bt> All channels</span></a></h1>"
                     f"<p class=lede>{inline(lede)}</p></header>")
        brief_dir = docs / slug
        if briefs:
            brief_dir.mkdir(parents=True, exist_ok=True)
            order = sorted((v for v, b in briefs.items() if b.get("path")),
                           key=lambda v: (briefs[v]["published"], v), reverse=True)
            title_of = {v: re.sub(r"\A# ", "", next((l for l in body(briefs[v]["path"]).splitlines() if l.startswith("# ")),
                                                     "# " + briefs[v]["fm"].get("title", v))) for v in order}
            known = {i["head"] for t in ins["themes"] for i in t["items"]}
            for k, vid in enumerate(order):
                prev = (order[k - 1], title_of[order[k - 1]]) if k > 0 else None
                nxt = (order[k + 1], title_of[order[k + 1]]) if k + 1 < len(order) else None
                (brief_dir / f"{vid}.html").write_text(
                    render_brief(briefs[vid]["path"], briefs[vid].get("fm", {}), slug, name, prev, nxt, known))
                latest.append((briefs[vid]["published"], slug, name, vid, title_of[vid], briefs[vid]["fm"]))
        if ins["themes"]:
            (docs / f"{slug}.html").write_text(page(name, head_html + render_wiki(ins, days, briefs, slug), cls="wiki-page"))
        else:
            (docs / f"{slug}.html").write_text(page(name, head_html + render_feed(days, ins, briefs, slug), wide=False))

        cards.append(f"<a class=chan href='{slug}.html'><span class=name>{esc(name)}</span>"
                     f"<span class=stats>{stats}</span><span class=go aria-hidden=true>→</span></a>")
    gh = GH_ICON.replace("width=14 height=14", "width=20 height=20")
    idx = (f"<header><h1 class=brand>{LOGO}<span class=wm>YTB</span><span class=tag-line>channel feed &amp; insights</span>"
           f"<a class=ghb href='{REPO}' target=_blank rel=noopener aria-label='Source on GitHub' title='Source on GitHub'>{gh}</a></h1>"
           "<div class=pitch><p class=lede><b>Keep up with a YouTube channel without watching it.</b></p>"
           "<p class=lede>Good channels post more hours of talks than anyone can watch, and you can't skim a video. "
           "So you either fall behind or burn evenings on talks that repeat each other, and the one idea three "
           "speakers agreed on never surfaces.</p>"
           "</div></header>"
           + (f"<section class=chans><h2>Channels</h2>{''.join(cards)}</section>" if cards else "<p class=empty>No channels yet.</p>")
           + render_latest(latest))
    (docs / "index.html").write_text(page("YTB : channel feed & insights", idx))
    print(f"rendered\t{len(cards)} channels\t{docs}/")


def main() -> None:
    global ROOT
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=str(ROOT))
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("add"); p.add_argument("url"); p.add_argument("--name"); p.add_argument("--about")
    p = sp.add_parser("new"); p.add_argument("slug"); p.add_argument("--limit", type=int, default=30)
    p = sp.add_parser("fetch"); p.add_argument("slug"); p.add_argument("ids", nargs="+"); p.add_argument("--force", action="store_true")
    p = sp.add_parser("skip"); p.add_argument("slug"); p.add_argument("id"); p.add_argument("reason"); p.add_argument("--title")
    p = sp.add_parser("pending"); p.add_argument("slug")
    sp.add_parser("render")
    a = ap.parse_args()
    ROOT = Path(a.root)
    {"add": cmd_add, "new": cmd_new, "fetch": cmd_fetch, "skip": cmd_skip,
     "pending": cmd_pending, "render": cmd_render}[a.cmd](a)


if __name__ == "__main__":
    main()
