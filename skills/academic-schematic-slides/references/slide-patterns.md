# Slide patterns

Layout recipe for each slide type. All coordinates are for 1920x1080 and follow `visual-system.md`. Each slide carries **strictly one concept**, one focal visual (never 3+ panels, and 2 panels `a/b` only for direct contrast), generous whitespace (35-45 % open), a noun-phrase title at (96, 104) with a role subtitle at (96, 146) (figure area starts at y = 170), and the footer chrome. Sample PNGs in `assets/samples/` calibrate the visual grammar (note: prefer splitting multi-zone samples like `03_architecture` across consecutive slides so each slide stays focused on one concept).

## Cover (`01_cover`)
- Only the title (as the user gave it). No date, author, affiliation, logo, unless requested.
- Orange-red vertical bar at x = 120 (width 14, rounded, 290-400 tall), vertically centred around y = 540.
- Title x = 178, 84-90 px bold. A title with a colon may be split: first part bold 84 px, second part regular 52 px on the next line.
- No footer, no page number.

## Section divider (`02_section`)
- Small "Section B" (30 px, muted), short orange-red rule (96 x 8, rounded), then the section name 100-112 px bold at x about 176. Everything left-aligned, vertical centre about 540. Page number bottom-right.
- Minimal: no pictures. Footer section label may be omitted.

## Concept / intuition slide
- Goal: make **one** idea visible in 2-3 seconds with a single large, clean drawing of the situation, not a definition.
- One scene or one direct contrast: a drawn physical setup (camera, ray, objects), two distributions, or before/after panels.
- Use panels a/b **only** when direct contrast IS the single concept ("situation" vs "consequence", "before" vs "after"). One pill (orange-red or neutral) can state the take-away in at most four words.
- Keep text minimal; no extra caption sentence.

## Mechanism / method slide
- A clean schematic of how **one** module or step works: the data in, the operation, the data out (~4-5 core elements max), drawn with the vocabulary of `figure-grammar.md`.
- Horizontal flow centred vertically with generous margins; short 1-3 word labels under objects; symbols directly on tensors and arrows.
- **Do not** cram an enlarged inset onto the same slide; place any zoomed-in internal detail on the **next slide** as its own dedicated focus slide (optionally showing a tiny dimmed mini-map of where it came from).
- Add a tag if the mechanism's source is uncertain.

## Architecture overview & build-up (`04_build_step2`, `05_build_step3`)
- **Default to sequential build-up rather than one crowded multi-zone overview.** Do **not** pack training branch + inference path + zoomed inset (`a`, `b`, `c`) onto one slide.
- Typical one-concept-per-slide sequence:
  1. **Slide k (Inference path)**: input -> encoder -> head -> output in the blue-tinted inference zone only.
  2. **Slide k+1 (Training branch / loss)**: same base untouched, adding the teal dashed training-only branch and loss node above.
  3. **Slide k+2 (Zoomed module detail)**: dedicated slide showing the interior of one key module (e.g., MLP/attention head) enlarged across the main canvas, not squeezed into a small corner box.
  4. **Slide k+3 (Inference view, optional)**: training-only parts greyed/removed to highlight test-time simplicity.
- Keep the base layout identical across build-up slides so the viewer's eye locks on the single newly added element.

## Two-way comparison / before-after (`06_concept_two_approaches`)
- Two equal panels (72-948 and 972-1848, y 170-810), letters a and b, dedicated to **one single contrast**. Same components drawn in both; differences carried by fill, marks, and a small quantitative bar or pill at the bottom of each panel.
- Title names the topic ("Frozen Backbone"); the conclusion is carried by the figure and one short annotation (`-9 %`, `2x faster`), not by a sentence. Subtitle `Method` or `Results`.
- If numbers are invented, tag `illustrative`.

## Results chart (`07_results_chart`)
- **One chart, one finding per slide.** Centre a single clean chart (either grouped bars OR a line plot—never both side-by-side on the same slide) generously across the canvas.
- Axis lines only; ticks at round values; unit in the axis caption; source or "mean +- s.d., n = ..." bottom-left; honesty tag if synthetic.
- Title names the measurement ("Holdout Results"); the direction of the finding is an arrow or a delta label on the chart ("-9 %"). Subtitle `Results`.
- Never more than 3-4 series per chart. Extra benchmarks, ablations, or metrics go on their own slides.

## Qualitative results (images)
- Rows = examples, columns = input / methods / ground truth, each cell a thumbnail with the same colour map; short column headers in muted 22 px; a shared colour bar once at the right. Mark the winner subtly (outline), not with text.

## Maths slide (`08_math_annotated`)
- One display equation at the top centre (size about 90 px), typeset from separate pieces so that each term has a known position.
- Under it, a small picture for each term (mask, prediction, target, curve...) in the colour that the term is typeset in, connected by thin elbow lines from the term to the picture; operators between pictures where they help.
- One plain-language gloss line at the bottom (optional, 26 px muted).
- Definitions appear on the pictures or beside terms, never as a separate legend list.
- Multi-line derivations: one step per slide, same position of the equation, the changed part in the accent colour.

## Table-like comparison (rare)
- Only when many methods are compared on many yes/no attributes: rows = methods, columns = attributes, filled dot (teal) = yes, hollow grey dot = no, purple `?` = to be confirmed, highlighted row for "ours" (teal tint), legend underneath. Column headers are two-line, 22-24 px bold.

## Parallel claims / multiple gaps
- Do **not** cram 4-5 claims or gaps onto one slide (neither as cards nor as a crowded row of mini-drawings).
- **Default**: give each key gap or claim its own focused slide with one clear schematic illustration. If an overview is needed first, show one simple visual map with 2-3 numbered landmarks, then expand one per slide.

## Timeline / plan
- Drawn axis with ticks, bars for periods in primary blue (orange-red only for the critical item), small pictograms or marks for milestones, labels of 1-3 words. Keep to one focused phase or at most 3-4 milestones per slide. Tag guesses `estimate`.

## Summary / take-away
- One single clean visual take-away per slide: either a simplified version of the main figure with at most 2-3 numbered pills, or one key take-away per slide. No sentences.
- Next steps / open questions: at most 3 short noun-phrase items (not a long dense list), or split into individual focus slides.

## Common additions
- Legend row (y = 978) whenever fixed semantics are used.
- Source note (bottom-right, 20 px) when numbers or figures come from one source; "synthetic example scene" when thumbnails are synthetic.
- Honesty tag at the element it concerns, not in the footer.
