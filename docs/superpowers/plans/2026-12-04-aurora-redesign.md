# Soft Aurora Redesign Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Restyle `index.html` into the Soft Aurora light-gradient design with a centred layout and a centred sticky navbar whose labels scramble through letter swaps.

**Architecture:** One static HTML file. The CSS and markup are replaced, and the existing script (ALGS, valid, MIS, render, renderTable, simulate) is kept unchanged except for element lookups that move. The navbar adds one small script block: a pure frame generator plus a player.

**Tech Stack:** HTML, CSS and vanilla JS. Google Fonts IBM Plex Sans and Mono. No libraries.

**Spec:** `docs/superpowers/specs/2026-12-04-aurora-redesign-design.md`

## Global Constraints
- Single `index.html`, no libraries, served as a static file (Live Server, Vercel, GitHub Pages).
- Light only. Palette: page `#fbfaff`; blobs lavender `#cdbdff`, peach `#ffd4bd`, mint `#c2f0dd`; text `#1d1633`; primary violet `#6a4bff`; mistake red `#d7262b`.
- Fonts: IBM Plex Sans for text, IBM Plex Mono for digits and nav labels.
- Nav labels: `Checker`, `Typos`, `Results`, `How it works`, linking to `#checker`, `#typos`, `#results`, `#how`.
- The scramble lasts about 400ms and has 3–4 typo frames, then the true label. None when `prefers-reduced-motion: reduce`.
- No horizontal scroll at 375px. Touch targets ≥ 44px. Visible focus rings.
- Element ids the script relies on stay: `algs, num, gen, mis, tag, vtext, strip, sum, orig, t2lede, t2, t3`.

## Review Focus
1. **Phone at 375px:** the nav pill with all four labels must fit on one line without overflowing the page. Test in Task 2.
2. **Rapid re-hover:** hovering a label again mid-scramble must still end on the true label, never a scrambled one. Test in Task 2.
3. **Keyboard users:** tabbing onto a nav link triggers the scramble and shows a focus ring. Test in Task 2.
4. **Red stays distinct:** the Invalid tag and the changed digit cells remain `#d7262b`. Test in Task 1.
5. **Existing behaviour is untouched by the restyle:** all earlier browser checks (valid and invalid samples, bad input messages, typo button, chip loading, matrix rows) still pass. Test in Task 1.

---

### Task 1: Aurora look and centred layout

**Files:**
- Modify: `index.html`: replace `<style>` and the `<header>`/`<main>` markup, and keep `<script>` logic.

**Interfaces:**
- Produces: sections with ids `checker`, `typos`, `results`, `how`; an empty `<nav class="nav">` at the top of `<body>` for Task 2; CSS custom properties `--bg --ink --mut --violet --red --glass --line`.

- [ ] **Step 1: Write the browser check** (run in the preview tab via JS). It asserts:
  - `luhn 79927398713` gives Valid; `luhn 79927398710` gives Invalid with "Expected check digit 3"; `isbn 080442957X` gives Valid with "matches"; `luhn abc` gives "Use digits only."; `luhn 7` gives "Type at least two digits."
  - clicking `#mis` leaves `.cell.chg` count ≥ 1; clicking the first `.chip` gives Valid and "not detected"; `#t3` has 4 rows.
  - `getComputedStyle(document.querySelector('.tag.bad')).backgroundColor === 'rgb(215, 38, 43)'` after an invalid input.
  - `['checker','typos','results','how'].every(id => document.getElementById(id))`.
  - at 375px, `document.documentElement.scrollWidth === 375`.
- [ ] **Step 2: Run it on the current page.** Expected: FAIL only on the section ids (`checker`, `how` missing).
- [ ] **Step 3: Implement.**
  - Gradient: fixed full-page background with three blurred radial blobs over `#fbfaff`.
  - Glass cards: `rgba(255,255,255,.62)`, `backdrop-filter: blur(18px)`, 1px white edge, radius 20px.
  - Hero `#checker`, centred, max-width 880px: title, intro, pill tabs (active is violet), a large input with the two buttons beside it (stacked on phones), the digit strip centred, then the verdict, sum and original-number line.
  - Below it: `#typos` and `#results` cards in a 2-column grid at ≥ 900px, 1 column below that.
  - `#how` card: the four mistake types with examples, plus the three findings moved from the old notes.
  - Remove dark-mode tokens. Keep `.cell.chk` widening and the `Filled box` legend.
- [ ] **Step 4: Rerun the check.** Expected: every assertion passes, and the console shows no errors.
- [ ] **Step 5: Commit.** `git add index.html && git commit -m "Restyle web demo: Soft Aurora light gradient and centred layout"`

### Task 2: Centred navbar with letter-swap scramble

**Files:**
- Modify: `index.html`: fill `<nav class="nav">`, add nav CSS, and add a second script block after the main one.

**Interfaces:**
- Consumes: section ids from Task 1.
- Produces: `scrambleFrames(word: string, rand: () => number): string[]` returns 3–4 frames, each a neighbour or jump swap of two **different letters** of `word` (spaces never move), followed by `word` itself as the last element. Also `playScramble(link: HTMLElement): void`.

- [ ] **Step 1: Write the browser check.** It asserts:
  - for each label, `f = scrambleFrames(label, Math.random)`: `f.at(-1) === label`, `4 <= f.length && f.length <= 5`, every frame has `label.length` characters with the same sorted letters, and spaces sit at the same indexes.
  - hovering `a[href="#typos"]` twice 100ms apart, then waiting 700ms, leaves `textContent === 'Typos'`.
  - focusing `a[href="#results"]` via `.focus()` changes its text within 120ms, and `getComputedStyle(link).outlineStyle !== 'none'`.
  - the link's `getBoundingClientRect().width` is identical before and during the scramble.
  - at 375px, the nav's `scrollWidth <= clientWidth` and the page `scrollWidth === 375`.
  - with reduced motion emulated, hover leaves the text unchanged at 120ms.
- [ ] **Step 2: Run it.** Expected: FAIL with `scrambleFrames is not defined`.
- [ ] **Step 3: Implement.**
  - The nav is a sticky glass pill, centred (`position:sticky; top:12px; margin-inline:auto; width:max-content; max-width:calc(100% - 32px)`). Links use Plex Mono at 14–15px with 44px height; the active link has a violet background.
  - `playScramble` cancels any running timer on that link, then steps through frames every ~100ms, always writing the final label last. It skips when `matchMedia('(prefers-reduced-motion: reduce)').matches`. It runs on `mouseenter`, `focus` and `click`.
  - An `IntersectionObserver` named `navObserver` marks the link of the section in view with `aria-current="true"`.
  - Labels keep the width fixed because swaps only reorder characters of a monospace label.
- [ ] **Step 4: Rerun the Task 2 and Task 1 checks.** Expected: all pass, with no console errors.
- [ ] **Step 5: Commit.** `git add index.html && git commit -m "Add centred navbar with letter-swap scramble"`

### Task 3: Final visual pass

**Files:** none new.

- [ ] **Step 1:** Take screenshots at desktop width and at 375px. Check that the gradient is visible, the cards read clearly, red stands out, and nothing overlaps.
- [ ] **Step 2:** Run `python3 lab.py test`. Expected: `All self-tests passed.` (unchanged file, sanity check).
- [ ] **Step 3:** Report to the user. Pushing to GitHub happens only when they ask.
