# Harsh Shah carousel style

Use this file to turn a researched topic into an Instagram carousel made of HTML slides.
Copy the code below and change only the words. Do not invent new colors, fonts or layouts.

## The look in one line

Near-black page, big plain white headlines, one handwritten gold phrase, and a glow of gold dots in one corner. Calm, confident, lots of empty space.

## Do this, in order

1. Write the text for every slide first. Follow "Words" below.
2. Pick a layout for each slide from "Slides".
3. Save only the `<section>` blocks as `slides.html` in today's folder. No `<html>`, no `<style>`. `render.py` adds the rest.
4. Go through the checklist at the end.

## Colors

Use only these.

| Name  | Hex       | Use it for                                                          |
| ----- | --------- | ------------------------------------------------------------------- |
| Ink   | `#0D0C0A` | Background of every slide                                           |
| Paper | `#F8F6F1` | Headlines and important text                                        |
| Gold  | `#FFD23F` | The one accent: script phrase, dots, winning bar, item titles, link |
| Sand  | `#D5D2C8` | Body text                                                           |
| Stone | `#B5B2A8` | Small labels, page number, the "before" number                      |
| Line  | `#35332D` | Thin divider lines                                                  |
| Edge  | `#77746B` | Outline of the "before" bar                                         |

Gold covers a small part of each slide. Never use gold for a full paragraph or a background.

## Fonts

| Font                     | Use it for                            |
| ------------------------ | ------------------------------------- |
| **Nohemi** Medium (500)  | Headlines, names, labels, item titles |
| **Nohemi** Regular (400) | Body text                             |
| **Meow Script**          | The gold handwritten phrase only      |

- The Nohemi files live in the `fonts` folder of the project.
- Meow Script loads from Google Fonts.
- If the Nohemi files are missing, the base file uses Outfit instead. Do not pick another font.
- No bold heavier than 500. No italics. No ALL CAPS.

## The accents

1. **Handwritten gold phrase.** The signature of the style. One per slide at most, 1 to 3 words, inside a headline. Put it on the words that matter most: the result, the surprise or the promise. Always use it on the cover and the last slide.
2. **Gold dots.** A dot pattern that is strong in one corner and fades out. Every slide has it, in one corner only: top right (`dots-tr`) or bottom right (`dots-br`). Use top right on the cover, then switch between the two. Never use the left corners, because the logo and sources sit there.
3. **The H mark.** The small grid logo at the top left of every slide, next to "Harsh Shah". Never redraw it, recolor it or make it big.
4. **Bars.** For before and after numbers. Before is an empty outline. After is solid gold. Bar lengths must match the real numbers.

Do not use: emojis, stock photos, icons, gradients, shadows, glass effects, rounded cards, boxes around text, or a second accent color.

## Words

- 6 to 8 slides. One idea per slide.
- Cover headline: 4 to 8 words that name a result or a problem.
- Other headlines: 8 words or fewer. Body text: 25 words or fewer per slide.
- Plain, short sentences. Write like you are explaining it to a business owner.
- Use sentence case. Do not end headlines with a full stop.
- Every number needs a real source. Put it at the bottom of that slide, like `Source: Stack Overflow survey, 2026`.
- Never invent numbers, quotes, clients or results. Never say Harsh did something unless he gave you that fact.
- If a text is too long for its slide, cut words. Do not make the text smaller.

### Order of slides

| Slide  | Job                       | Layout                              |
| ------ | ------------------------- | ----------------------------------- |
| 1      | Stop the scroll           | Cover                               |
| 2      | Say why it matters        | Statement                           |
| 3 to 6 | Teach, one point each     | Big number, Bars, List or Statement |
| Last   | Tell them what to do next | Closing                             |

Do not use the same layout three times in a row.

## Base file

`render.py` uses this for every post. Do not copy or change it.

```html base.html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>Carousel</title>
    <link
      rel="stylesheet"
      href="https://fonts.googleapis.com/css2?family=Meow+Script&family=Outfit:wght@400;500&display=swap"
    />
    <style>
      @font-face {
        font-family: Nohemi;
        font-weight: 500;
        src: url(../../fonts/Nohemi-Medium.ttf);
      }
      @font-face {
        font-family: Nohemi;
        font-weight: 400;
        src: url(../../fonts/Nohemi-Regular.ttf);
      }
      :root {
        --ink: #0d0c0a;
        --paper: #f8f6f1;
        --gold: #ffd23f;
        --sand: #d5d2c8;
        --stone: #b5b2a8;
        --line: #35332d;
        --edge: #77746b;
      }
      * {
        box-sizing: border-box;
        margin: 0;
        padding: 0;
      }
      body {
        background: #000;
      }
      .slide {
        width: 1080px;
        height: 1350px;
        position: relative;
        overflow: hidden;
        background: var(--ink);
        color: var(--paper);
        font:
          400 40px/1.4 Nohemi,
          Outfit,
          sans-serif;
        padding: 84px;
        display: flex;
        flex-direction: column;
      }
      .slide > * {
        position: relative;
        z-index: 1;
      }

      /* gold dots: fine dots fade out wide, bigger dots sit in the corner */
      .slide::before,
      .slide::after {
        content: "";
        position: absolute;
        inset: 0;
        z-index: 0;
        background-size: 18px 18px;
      }
      .slide::before {
        background-image: radial-gradient(
          circle,
          var(--gold) 1.6px,
          transparent 2.2px
        );
        opacity: 0.38;
        -webkit-mask-image: radial-gradient(
          circle 640px at var(--c),
          #000,
          transparent
        );
        mask-image: radial-gradient(
          circle 640px at var(--c),
          #000,
          transparent
        );
      }
      .slide::after {
        background-image: radial-gradient(
          circle,
          var(--gold) 3.4px,
          transparent 4px
        );
        opacity: 0.6;
        -webkit-mask-image: radial-gradient(
          circle 360px at var(--c),
          #000,
          transparent
        );
        mask-image: radial-gradient(
          circle 360px at var(--c),
          #000,
          transparent
        );
      }
      .dots-tr {
        --c: 100% 0;
      }
      .dots-br {
        --c: 100% 100%;
      }

      .top {
        display: flex;
        align-items: center;
        gap: 18px;
        font-size: 32px;
        line-height: 1;
        font-weight: 500;
      }
      .top svg {
        width: 42px;
        height: 42px;
        flex: none;
      }
      .top span {
        margin-left: auto;
        color: var(--stone);
        font-weight: 400;
      }
      .dots-tr .top span {
        display: none;
      }
      .body {
        flex: 1;
        display: flex;
        flex-direction: column;
        justify-content: center;
        gap: 44px;
      }
      .foot {
        font-size: 28px;
        line-height: 1.4;
        color: var(--stone);
        min-height: 40px;
        max-width: 600px;
      }

      h1 {
        font-weight: 500;
        font-size: 124px;
        line-height: 1.08;
        letter-spacing: -0.02em;
        text-wrap: balance;
      }
      h2 {
        font-weight: 500;
        font-size: 88px;
        line-height: 1.12;
        letter-spacing: -0.02em;
        text-wrap: balance;
      }
      h1 em,
      h2 em {
        font-family: "Meow Script", cursive;
        font-style: normal;
        font-weight: 400;
        font-size: 1.32em;
        line-height: 0.75;
        letter-spacing: 0;
        color: var(--gold);
      }
      p {
        font-size: 44px;
        color: var(--sand);
        max-width: 860px;
        text-wrap: pretty;
      }

      .big {
        font-weight: 500;
        font-size: 300px;
        line-height: 0.9;
        letter-spacing: -0.04em;
        color: var(--gold);
      }
      .items {
        display: flex;
        flex-direction: column;
      }
      .items div {
        border-top: 2px solid var(--line);
        padding: 32px 0;
      }
      .items h3 {
        font-weight: 500;
        font-size: 48px;
        line-height: 1.2;
        color: var(--gold);
        margin-bottom: 8px;
      }
      .items p {
        font-size: 38px;
      }
      .bars {
        display: flex;
        flex-direction: column;
        gap: 22px;
      }
      .bars b {
        font-weight: 500;
        font-size: 40px;
      }
      .bars i {
        display: block;
        height: 84px;
      }
      .bars .before i {
        border: 4px solid var(--edge);
      }
      .bars .after i {
        background: var(--gold);
      }
      .bars .before b {
        color: var(--stone);
      }
      .bars div {
        display: flex;
        flex-direction: column;
        gap: 12px;
      }
      .link {
        color: var(--gold);
        font-weight: 500;
      }
    </style>
  </head>
  <body>
    <!-- the H mark, defined once -->
    <svg width="0" height="0" style="position:absolute">
      <symbol id="mark" viewBox="0 0 37 37">
        <g fill="#F8F6F1">
          <path
            d="M0 0h11v11H0zM0 13h11v11H0zM0 26h11v11H0zM26 0h11v11H26zM26 13h11v11H26zM26 26h11v11H26z"
          />
        </g>
        <path fill="#FFD23F" d="M13 13h11v11H13z" />
      </symbol>
    </svg>

    <!-- PASTE SLIDES HERE -->
  </body>
</html>
```

## Slides

The words here are examples. Replace all of them. Set the page number on every slide, like `2/7`. It hides itself when the dots are in the top right.

### Cover

```html
<section class="slide dots-tr">
  <div class="top">
    <svg><use href="#mark" /></svg>Harsh Shah<span>1/7</span>
  </div>
  <div class="body">
    <h1>Your dashboard isn't slow, it's <em>overworked</em></h1>
    <p>Three fixes to try before you pay for a bigger server.</p>
  </div>
  <div class="foot">Swipe</div>
</section>
```

### Statement

```html
<section class="slide dots-br">
  <div class="top">
    <svg><use href="#mark" /></svg>Harsh Shah<span>2/7</span>
  </div>
  <div class="body">
    <h2>A bigger server only <em>hides it</em></h2>
    <p>
      If the code loads everything at once, it will fill any amount of memory
      you give it.
    </p>
  </div>
  <div class="foot"></div>
</section>
```

### Big number

Keep the number to 4 characters or fewer, like `83%` or `10x`.

```html
<section class="slide dots-tr">
  <div class="top">
    <svg><use href="#mark" /></svg>Harsh Shah<span>3/7</span>
  </div>
  <div class="body">
    <div class="big">83%</div>
    <h2>less time to run the same report</h2>
  </div>
  <div class="foot">Source: Harsh Shah, dashboard project, 2025</div>
</section>
```

### Bars

The before bar is always `width:100%`. The after bar is `after / before x 100`. Here 12 / 32 = 37.5%.

```html
<section class="slide dots-br">
  <div class="top">
    <svg><use href="#mark" /></svg>Harsh Shah<span>4/7</span>
  </div>
  <div class="body">
    <h2>Same dashboard, <em>less memory</em></h2>
    <div class="bars">
      <div class="before"><b>Before: 32 GB</b><i style="width:100%"></i></div>
      <div class="after"><b>After: 12 GB</b><i style="width:37.5%"></i></div>
    </div>
  </div>
  <div class="foot">Source: Harsh Shah, dashboard project, 2025</div>
</section>
```

### List

Two or three items. Never four.

```html
<section class="slide dots-tr">
  <div class="top">
    <svg><use href="#mark" /></svg>Harsh Shah<span>5/7</span>
  </div>
  <div class="body">
    <h2>What to change first</h2>
    <div class="items">
      <div>
        <h3>Batching</h3>
        <p>Process records in groups, not all in one go.</p>
      </div>
      <div>
        <h3>Temporary views</h3>
        <p>Work out shared steps once, then reuse them.</p>
      </div>
      <div>
        <h3>Caching</h3>
        <p>Don't recalculate a result you already have.</p>
      </div>
    </div>
  </div>
  <div class="foot"></div>
</section>
```

### Closing

Ask for one action only.

```html
<section class="slide dots-br">
  <div class="top">
    <svg><use href="#mark" /></svg>Harsh Shah<span>7/7</span>
  </div>
  <div class="body">
    <h2>Waiting on a <em>slow report?</em></h2>
    <p>
      Send me a message and tell me what it does. Or see my work at
      <span class="link">shahharsh.vercel.app</span>
    </p>
  </div>
  <div class="foot">
    I build AI agents and automations for agencies and startups
  </div>
</section>
```

## Checklist

All of these must be true. If you can see images, look at every JPG too.

- [ ] Every slide is 1080 x 1350, and no text is cut off or overlapping.
- [ ] Each slide has one idea and at most one handwritten gold phrase.
- [ ] The gold phrase is in Meow Script and everything else is in Nohemi.
- [ ] Dots sit in one right-hand corner, and all text is easy to read.
- [ ] Page numbers are in order and the total is right.
- [ ] Every number has a source, and bar lengths match the numbers.
- [ ] None of the example words from this file are left, unless they are true for this topic.
- [ ] The cover makes sense on its own at the size of a phone thumbnail.
