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
