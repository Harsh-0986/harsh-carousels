# Setup

For Mac or Linux. You do this once, in about seven steps. Run every command from this folder.

You need Node 22.19 or newer, Python 3, git and the GitHub CLI (`gh`).

## 1. Install

```bash
npm install -g --ignore-scripts @earendil-works/pi-coding-agent
python3 -m venv .venv
.venv/bin/pip install requests playwright
.venv/bin/playwright install chromium
```

## 2. Create the scripts

They are stored inside the guides. This pulls them out. Run it again if you ever edit a guide.

````bash
awk '/^```(python|html|sh) [a-z]+\.(py|html|sh)$/{f=$2;printf "" > f;next} /^```$/{f="";next} f{print > f}' design.md publish.md SETUP.md
chmod +x run.sh
mkdir -p posts fonts
ls render.py publish.py base.html run.sh
````

Copy `Nohemi-Medium.ttf` and `Nohemi-Regular.ttf` into `fonts`. Without them the slides use Outfit.

## 3. Add your model and search keys

- OpenRouter key: https://openrouter.ai/keys
- Tavily key (web search): https://app.tavily.com

Create a file called `.env`:

```
OPENROUTER_API_KEY=paste-here
TAVILY_API_KEY=paste-here
MODEL=openrouter/nvidia/nemotron-3.5-super-vl:free
```

To change model, change the `MODEL` line. `pi --list-models nemotron` shows the names Pi knows.

## 4. Create the public GitHub repo

Instagram only accepts images from a public link, so the finished slides go to a public repo.
Your keys, fonts and notes stay on your computer.

```bash
printf '%s\n' '.env' '.env.*' '.venv/' 'fonts/' '__pycache__/' 'run.log' 'posts/*/*' '!posts/*/slide-*.jpg' > .gitignore
git init -b main
git add .
git status --short
```

Check that no `.env` file is in that list. Then:

```bash
git commit -m "Carousel agent"
gh auth login
gh auth setup-git
gh repo create harsh-carousels --public --source . --push
```

## 5. Connect Instagram

1. In the Instagram app, switch @harshshah.codes to a professional account (Creator is fine).
2. Go to https://developers.facebook.com/apps, create an app, choose the Business type if asked, and add Instagram to it.
3. Open Instagram, then "API setup with Instagram login". If it asks for a tester, add @harshshah.codes under App roles and accept the invite in Instagram's website settings.
4. Make sure these two permissions are on: `instagram_business_basic` and `instagram_business_content_publish`.
5. Click "Generate token" next to @harshshah.codes, log in and copy the token.

Create a file called `.env.instagram`:

```
IG_TOKEN=paste-here
IG_USERNAME=harshshah.codes
GITHUB_REPO=Harsh-0986/harsh-carousels
```

Check it:

```bash
.venv/bin/python publish.py --check
```

You should see `OK, connected to @harshshah.codes`.
The token lasts 60 days and renews itself after each post. If nothing is posted for 60 days, make a new one.

## 6. Test without posting

```bash
./run.sh "Do the full run, but add --dry-run to the publish command so nothing is posted."
```

This takes a few minutes. Look at the slides in `posts`. When you like them, post for real:

```bash
./run.sh
```

## 7. Run it every day at 6 PM

```bash
(crontab -l 2>/dev/null; echo "0 18 * * * PATH='$PATH' '$PWD/run.sh'") | crontab -
```

- Your computer must be on and awake at that time. For a guaranteed daily post, put the folder on a small always-on server.
- See what happened: `tail -50 run.log`
- Stop it: `crontab -e`, then delete the line with `run.sh`.

---

```sh run.sh
#!/bin/sh
# Makes and publishes one carousel
cd "$(dirname "$0")" || exit 1
set -a; . ./.env; set +a
echo "=== $(date)" >> run.log
pi --model "$MODEL" --no-session -p "${1:-Make and post one carousel from start to finish, following AGENTS.md.}" 2>&1 | tee -a run.log
```
