<p align="center"><img src="docs/hero.png" alt="Akshara: Kannada and English handwriting practice for children" width="100%"></p>

<h1 align="center">ಅಕ್ಷರ · Akshara</h1>

<p align="center">
  <b>A handwriting tutor for children learning ಕನ್ನಡ and English.</b><br>
  Trace a letter with your finger, earn stars, and learn the right stroke order from a native speaker's recordings.
</p>

<p align="center">
  <a href="https://akshara-kali-5n4.pages.dev/"><b>▶ Try it live</b></a> ·
  works on phones, tablets and desktops · no sign-up, no ads, nothing to install
</p>

---

## What it does

| | |
|---|---|
| **7 letter sets** | ಸ್ವರಗಳು (15 vowels), ವ್ಯಂಜನಗಳು (34 consonants), **ಕಾಗುಣಿತ** (34 × 15 = 510 forms such as ಕಾ ಕಿ ಕು), ಅಂಕಿಗಳು (೦–೯), 0–9, ABC and abc |
| **Trace, then write** | Trace mode shows a dotted track; Write mode hides it and checks the shape from memory |
| **Fair 1–3★ scoring** | Measures how much of the letter you covered *and* how closely you stayed on it; scribbling or colouring the letter in scores nothing |
| **Real stroke order** | The demo pencil, start dot and direction arrow follow strokes **recorded by a native Kannada speaker**, so children learn the order a teacher would teach |
| **Finger-lift rule** | Lifting the finger more often than the letter needs caps the score at 2★ and shows a gentle reminder |
| **Gentle guidance** | Green progress as you trace, an orange line and small buzz when you leave the track, and the demo replays after two misses in a row |
| **Bilingual UI** | Switch every label between ಕನ್ನಡ and English with one button; letters are read aloud where the device has a voice |
| **Private** | Progress is saved only on the device (localStorage). No accounts, no tracking |

## Screenshots

<table>
  <tr>
    <td align="center"><img src="docs/screenshots/01-home-kannada.png" width="230"><br><sub>Home: Kannada vowels</sub></td>
    <td align="center"><img src="docs/screenshots/02-kagunita.png" width="230"><br><sub>ಕಾಗುಣಿತ: pick a consonant, practise all 15 forms</sub></td>
    <td align="center"><img src="docs/screenshots/03-home-english.png" width="230"><br><sub>English UI with ABC</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/screenshots/04-practice-start.png" width="230"><br><sub>Start dot and arrow show where to begin</sub></td>
    <td align="center"><img src="docs/screenshots/05-tracing.png" width="230"><br><sub>Green progress while tracing</sub></td>
    <td align="center"><img src="docs/screenshots/06-three-stars.png" width="230"><br><sub>Finished: auto-check, 3★</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/screenshots/07-show-me.png" width="230"><br><sub>"Show me": the pencil draws the recorded strokes</sub></td>
    <td align="center"><img src="docs/screenshots/08-scribble-rejected.png" width="230"><br><sub>Scribbling over the letter scores 0★</sub></td>
    <td></td>
  </tr>
</table>

**Desktop**

<img src="docs/screenshots/09-desktop-home.png" width="49%"> <img src="docs/screenshots/10-desktop-practice.png" width="49%">

## How the scoring works

A child's trace is compared with the letter on a 128 × 128 grid:

1. **Centre line.** The letter is rendered from the font, then reduced to a one-pixel centre line with **Zhang–Suen thinning**. A **chamfer distance map** gives every pixel its distance to that line and to the letter's outline.
2. **Coverage.** How much of the centre line the child's strokes passed over.
3. **Precision.** The share of the child's path that stayed within a narrow band of the centre line.
4. **Anti-scribble caps.** The ink's total length is compared with the centre line's length, and ink in the letter's empty spaces is counted. Too much of either caps the stars, so zig-zagging or colouring the letter in cannot earn a good score.
5. **Stroke count.** Kannada letters are compared against the native-speaker recording: more finger lifts than the teacher used caps the result at 2★.

Stars need both coverage and precision (3★ in Trace mode: ≥ 88 % coverage and ≥ 85 % precision), so a child can't win by being fast or by being sloppy.

<img src="docs/screenshots/code-scoring.png" alt="score() function">

<details>
<summary>More code</summary>

<img src="docs/screenshots/code-thinning.png" alt="Zhang–Suen thinning">
<img src="docs/screenshots/code-check.png" alt="Finger-lift rule">

</details>

## Native-speaker stroke data

The first version guessed stroke order from the font outline. For Kannada that was often wrong: wrong start points, wrong direction, wrong number of lifts. So I built a small **stroke recorder** (`tools/stroke-recorder.html`) and recorded all 59 Kannada letters and numerals myself, as a native speaker:

1. Record each letter on a phone, on exactly the same square layout the app uses (coordinates 0–1000).
2. Simplify the paths with Ramer–Douglas–Peucker (`tools/compact_strokes.py`): about 2,900 points, 30 KB in total.
3. Embed the data in the app as `TEACHER`. The demo pencil, the start dot, the arrow and the finger-lift rule all read from it.

The recorder also checks each recording against the scoring rules, so every reference stroke is one a child copying it would get 3★ for. ಕಾಗುಣಿತ recordings are next.

## Tech

- **One HTML file**, about 77 KB: plain JavaScript, Canvas 2D and Pointer Events. No framework, no build step, no dependencies.
- Fonts: Noto Sans Kannada and Baloo Tamma 2 (Google Fonts).
- Speech: the Web Speech API, where the device has a Kannada or English voice.
- Hosting: Cloudflare Pages, with security headers in `app/_headers`.

## Run it locally

```bash
git clone https://github.com/<your-username>/akshara.git
cd akshara/app
python -m http.server 8000
# open http://localhost:8000
```

To deploy, upload the `app/` folder to any static host (Cloudflare Pages, Netlify, GitHub Pages).

## Project layout

```
app/                      the web app (deploy this folder)
  index.html              all UI, scoring, guidance and stroke data
  _headers                Cloudflare security headers
  logo.png, *.png         icons
tools/
  stroke-recorder.html    tool used to record native-speaker strokes
  compact_strokes.py      simplifies recordings into the app's TEACHER data
  teacher-strokes.json    the current stroke data (59 letters)
docs/                     README images
```

## Roadmap

- [x] Kannada vowels, consonants and numerals; English letters and numbers
- [x] Scribble-resistant scoring
- [x] Native-speaker stroke order and finger-lift rule
- [ ] Native-speaker recordings for all ಕಾಗುಣಿತ forms
- [ ] Recorded audio for each letter, for devices without a Kannada voice
- [ ] Simple progress view for parents

## Credits

Designed and built by **PR**, with AI-assisted development (Claude). Stroke-order data recorded by the author.
