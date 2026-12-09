# Slides

The presentation is one Markdown file, `slides.md`, written with [Marp](https://marp.app/).
Slides are separated by `---`. Text inside `<!-- ... -->` is the speaker notes for that slide.

## Editing

1. Install the VS Code extension **"Marp for VS Code"**.
2. Open `slides.md` and click the preview icon (top right). The preview updates while you type.
3. Every slide has an `Owner: ___` line in its notes. Put your name there, then you only edit your own slides, which avoids merge conflicts.

Yellow boxes (`<div class="todo">`) are placeholders for things we don't have yet (milestone 2, final model).

## Charts

The charts are made by `make_images.py` and saved in `images/`. The numbers are typed at the top of that file, copied from `baseline.ipynb`. When results change:

```bash
uv run python slides/make_images.py
```

Then the slides pick up the new pictures automatically. Never edit the PNGs by hand.

## Export

In VS Code: Marp icon → **Export slide deck** → PDF or PowerPoint (`.pptx`).

Or from the terminal:

```bash
npx @marp-team/marp-cli slides/slides.md --pdf --allow-local-files
```

## Timing (12 minutes)

| slide | min |
|---|---|
| title | 0.5 |
| business problem | 1 |
| data | 1 |
| cleaning | 1 |
| how we measure | 1 |
| baseline | 1 |
| what it means for the bank | 1.5 |
| credit history | 1 |
| final model | 1.5 |
| fairness | 1 |
| recommendation | 1 |
| questions | 0.5 |
| **total** | **12** |
