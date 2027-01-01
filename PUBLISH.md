# Caption, render, publish

## 1. Caption

Save `caption.txt` in today's folder.

- First line: the problem or result, under 100 characters. It shows before "more".
- Then 3 to 6 short sentences that add something the slides don't say.
- Then one easy question for the comments.
- Then `Sources:` with the source names, no links. Links don't work in captions.
- Last line: 3 to 5 specific hashtags.
- Under 1,500 characters. No emojis.

## 2. Render

```bash
.venv/bin/python render.py posts/TODAYS-FOLDER
```

It makes `slide-01.jpg` and so on, and prints `OK` or a list of problems.
Fix every problem in `slides.html` by cutting words, then run it again. Never shrink the text.

## 3. Publish

Only after render prints `OK`:

```bash
.venv/bin/python publish.py posts/TODAYS-FOLDER
```

It uploads the slides, posts the carousel, updates `posted.md` and prints the link.
Run it once. If it fails, do not run it again. Follow "When something fails" in `AGENTS.md`.

---

# Scripts

You do not need to read past this line. `SETUP.md` turns these blocks into files.

```python render.py
import pathlib, re, sys
from playwright.sync_api import sync_playwright

root = pathlib.Path(__file__).resolve().parent
folder = pathlib.Path(sys.argv[1]).resolve()
ok = folder / "render.ok"
ok.unlink(missing_ok=True)
for old in folder.glob("slide-*.jpg"):
    old.unlink()
slides = (folder / "slides.html").read_text(encoding="utf-8")
slides = re.sub(r"(?is)<(script|style|iframe|link)\b.*?(</\1>|/?>)", "", slides)
base = (root / "base.html").read_text(encoding="utf-8")
page_file = folder / "carousel.html"
page_file.write_text(base.replace("<!-- PASTE SLIDES HERE -->", slides), encoding="utf-8")

CHECK = """s => {
  const out = [], S = s.getBoundingClientRect(), body = s.querySelector('.body'), foot = s.querySelector('.foot'), top = s.querySelector('.top');
  if (!body || !foot || !top) return ['needs .top, .body and .foot'];
  if (!s.matches('.dots-tr,.dots-br')) out.push('needs dots-tr or dots-br');
  const kids = [...body.children].map(e => e.getBoundingClientRect());
  if (!kids.length) return ['is empty'];
  if (Math.min(...kids.map(k => k.top)) < top.getBoundingClientRect().bottom + 16) out.push('text runs into the logo, cut words');
  if (Math.max(...kids.map(k => k.bottom)) > foot.getBoundingClientRect().top - 8) out.push('text runs into the footer, cut words');
  if (foot.getBoundingClientRect().bottom > S.bottom - 60) out.push('text runs off the bottom, cut words');
  const w = document.createTreeWalker(s, NodeFilter.SHOW_TEXT); let n;
  while (n = w.nextNode()) {
    if (!n.data.trim()) continue;
    const r = document.createRange(); r.selectNodeContents(n);
    const b = r.getBoundingClientRect();
    if (b.width && (b.right > S.right - 40 || b.left < S.left + 40)) out.push('text is too wide: ' + n.data.trim().slice(0, 40));
  }
  if (s.querySelectorAll('em').length > 1) out.push('has more than one gold phrase');
  const list = s.querySelectorAll('.items > div').length;
  if (list > 3) out.push('has more than 3 list items');
  if (s.querySelector('.big,.bars') && !/source:/i.test(foot.textContent)) out.push('shows a number but has no Source in the footer');
  return out;
}"""

problems = []
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1080, "height": 1350})
    page.goto(page_file.as_uri())
    page.evaluate("document.fonts.ready.then(() => 1)")
    page.wait_for_timeout(1000)
    found = page.query_selector_all(".slide")
    if not 6 <= len(found) <= 8:
        problems.append(f"{len(found)} slides, needs 6 to 8")
    if not page.evaluate("document.fonts.check('40px \"Meow Script\"') && [...document.fonts].some(f => f.family.includes('Meow') && f.status === 'loaded')"):
        problems.append("the gold handwriting font did not load, check the internet connection and that the cover has an <em>")
    for n, s in enumerate(found, 1):
        problems += [f"slide {n} {m}" for m in s.evaluate(CHECK)]
        label = s.evaluate("s => (s.querySelector('.top span')||{}).textContent || ''").strip()
        if label != f"{n}/{len(found)}":
            problems.append(f"slide {n} page number is '{label}', should be {n}/{len(found)}")
        s.screenshot(path=str(folder / f"slide-{n:02}.jpg"), type="jpeg", quality=95)
    for n in {1, len(found)}:
        if found and not found[n - 1].query_selector("em"):
            problems.append(f"slide {n} needs a gold phrase")
    browser.close()

if problems:
    print("PROBLEMS\n- " + "\n- ".join(problems))
    sys.exit(1)
ok.write_text("ok")
print(f"OK, {len(found)} slides")
```

```python publish.py
import datetime, pathlib, subprocess, sys, time
import requests

root = pathlib.Path(__file__).resolve().parent
env_file = root / ".env.instagram"
env = dict(l.strip().split("=", 1) for l in env_file.read_text().splitlines() if "=" in l and not l.startswith("#"))
TOKEN, REPO, NAME = env["IG_TOKEN"], env["GITHUB_REPO"], env["IG_USERNAME"]
API = "https://graph.instagram.com/v26.0"

def die(msg):
    print("NOT POSTED: " + msg.replace(TOKEN, "***"))
    sys.exit(1)

def call(method, path, **params):
    try:
        r = requests.request(method, f"{API}/{path}", data=params if method == "POST" else None,
                             params=params if method == "GET" else None,
                             headers={"Authorization": f"Bearer {TOKEN}"}, timeout=90)
        data = r.json()
    except (requests.RequestException, ValueError) as e:
        die(f"{path}: {e}")
    if r.status_code >= 400 or "error" in data:
        die(f"{path}: {data.get('error', data)}")
    return data

def git(*args):
    r = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)
    if r.returncode:
        die(f"git {args[0]}: {(r.stderr or r.stdout).strip()}")
    return r.stdout.strip()

me = call("GET", "me", fields="user_id,username")
if me["username"] != NAME:
    die(f"the token is for @{me['username']}, not @{NAME}")
if sys.argv[1] == "--check":
    print(f"OK, connected to @{NAME}")
    sys.exit()

dry = "--dry-run" in sys.argv
folder = pathlib.Path(sys.argv[1]).resolve()
rel = folder.relative_to(root).as_posix()
today = datetime.date.today().isoformat()
log = root / "posted.md"
marker = folder / "publishing.txt"
slides = sorted(folder.glob("slide-*.jpg"))
caption = (folder / "caption.txt").read_text(encoding="utf-8").strip()
if not (folder / "render.ok").exists(): die("render.py has not said OK")
if not (folder / "notes.md").exists() or "http" not in (folder / "notes.md").read_text(encoding="utf-8"): die("notes.md has no sources")
if f"| {today} |" in log.read_text(encoding="utf-8"): die("already posted today")
if marker.exists(): die("this folder was already sent once, check Instagram by hand")
if not 2 <= len(slides) <= 10: die("needs 2 to 10 slides")
if not 20 <= len(caption) <= 2200: die("the caption length is wrong")

# Instagram downloads the images from a public link, so they go to GitHub first
git("add", "--", *[s.relative_to(root).as_posix() for s in slides])
if git("diff", "--cached", "--name-only"):
    git("commit", "-m", f"Slides for {folder.name}")
git("push")
sha = git("rev-parse", "HEAD")
urls = [f"https://raw.githubusercontent.com/{REPO}/{sha}/{rel}/{s.name}" for s in slides]
for u in urls:
    for _ in range(10):
        if requests.get(u, timeout=30).status_code == 200: break
        time.sleep(3)
    else:
        die(f"image is not public: {u}. Is the GitHub repo public?")

def wait(cid):
    for _ in range(40):
        s = call("GET", cid, fields="status_code").get("status_code")
        if s == "FINISHED": return
        if s in ("ERROR", "EXPIRED"): die(f"Instagram could not process an image ({s})")
        time.sleep(3)
    die("Instagram took too long")

uid = me["user_id"]
kids = [call("POST", f"{uid}/media", image_url=u, is_carousel_item="true")["id"] for u in urls]
for k in kids: wait(k)
post = call("POST", f"{uid}/media", media_type="CAROUSEL", children=",".join(kids), caption=caption)["id"]
wait(post)
if dry:
    print("OK, dry run finished. Everything works and nothing was posted")
    sys.exit()

marker.write_text(post)
media = call("POST", f"{uid}/media_publish", creation_id=post)["id"]
title = caption.splitlines()[0].replace("|", "/")
with log.open("a", encoding="utf-8") as f:
    f.write(f"| {today} | {title} | {rel} | {media} |\n")
try:
    link = requests.get(f"{API}/{media}", params={"fields": "permalink"}, headers={"Authorization": f"Bearer {TOKEN}"}, timeout=60).json().get("permalink", media)
except (requests.RequestException, ValueError):
    link = media
print(f"POSTED {link}")

# keep the 60-day token alive
try:
    new = requests.get("https://graph.instagram.com/refresh_access_token", params={"grant_type": "ig_refresh_token", "access_token": TOKEN}, timeout=60).json().get("access_token")
    if new:
        env["IG_TOKEN"] = new
        env_file.write_text("".join(f"{k}={v}\n" for k, v in env.items()))
except (requests.RequestException, ValueError):
    print("Token refresh failed, it will try again next time")
subprocess.run("git add posted.md && git commit -m 'Update posted list' && git push", shell=True, cwd=root, capture_output=True)
```
