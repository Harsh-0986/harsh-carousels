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
