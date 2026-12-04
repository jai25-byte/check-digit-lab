# Check Digit Lab: Soft Aurora redesign (short design)

## Why
The user doesn't like the current colours (stark black, white and red) or the layout (controls left, digits right). They want a light theme with a gradient, a new layout, and a centred navbar whose links scramble with random letter swaps.

## Goals
- **Look:** a light pastel gradient background (lavender → peach → mint), with content on frosted-glass cards.
- **Layout:** a centred single-column hero, top to bottom:
  1. title and one-line intro
  2. rule tabs (Luhn | EAN-13 | ISBN-10 | Verhoeff) as pills
  3. a large search-style number input with "New valid number" and "Make a typo" buttons
  4. the giant digit strip (weights and values underneath, check digit highlighted)
  5. the verdict and the worked sum
- **Below the hero:** two glass cards side by side ("Every typo of this number" and "Results across 1,000 numbers"), stacking on phones. Then a short "How it works" card with the four mistake types and the three findings.
- **Navbar:** a floating, sticky pill centred at the top with links to Checker · Typos · Results · How it works. Each link scrolls to its section, and the current section is marked.
  - **Letter swap:** on hover, keyboard focus or tap, the label runs through 3–4 real typos (neighbour and jump swaps, e.g. `Tyops → Typso → Typos`) over about 400ms, then settles.
  - The labels are in monospace so the width never jitters.
  - The effect is off when the device has reduced motion turned on.

## Non-goals
- No change to the check-digit maths, the typo generators or the numbers shown.
- No new features. `lab.py` is untouched.

## Anti-goals (a failure even if it works)
- Red must still read instantly as "mistake". No pastel may compete with it.
- The page must never scroll sideways at 375px. The navbar must fit a phone without wrapping awkwardly.
- The letter swap must not make labels unreadable or shift the layout.

## Constraints
- Still one `index.html` with no libraries. It must keep working with Live Server, Vercel and GitHub Pages.
- Keyboard focus rings and 44px touch targets stay.

## Approaches considered
- **A. Soft aurora (chosen by the user):** a pastel gradient with glass cards and centred, number-first layout. Calm, modern, and keeps red distinct.
- B. Scanner: sky gradient, a barcode-label card and a laser sweep. More personality but more animation polish. Not chosen.
- C. Gradient header band: a bold band over a 3-column white dashboard. Reads as a dashboard and gets long on phones. Not chosen.

## My calls (the user can override)
- **Light only:** the current dark mode is dropped, because the user asked for a light theme and one fixed palette is simpler to make look right.
- **Palette:** page #fbfaff with gradient blobs in lavender #cdbdff, peach #ffd4bd and mint #c2f0dd; text #1d1633; primary buttons and the active tab in violet #6a4bff; mistakes stay red #d7262b.
- **Fonts:** IBM Plex Sans and IBM Plex Mono stay, so the digits keep their current shape. Nav labels use Plex Mono.

## Left to the builder
Exact gradient blob positions and sizes, the glass blur and opacity, the card radius, and the spacing scale.
