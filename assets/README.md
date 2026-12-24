# Diagrams and images

Explanatory diagrams for [Awesome Cyber Trust Mark](../README.md). They are licensed under CC BY 4.0, like the rest of the original material in this repository. You may reuse them, for example in a presentation, with attribution and a link to this repository.

| Image | What it shows | Chinese version |
|---|---|---|
| `how-it-works.png` | Who does what in the program, the path of a product, and the state of each part | `how-it-works.zh-Hant.png` |
| `timeline.png` | The dated steps since 2023, and the steps before the first label that have no date yet | `timeline.zh-Hant.png` |
| `what-is-certified.png` | What the program covers: what counts as the "IoT product", examples of covered products, what is outside the product, and what is not covered. Every statement is backed by an official quotation in [`docs/scope.md`](../docs/scope.md) | `what-is-certified.zh-Hant.png` |
| `social-card.png` | Preview image for links to this repository (1280 x 640), drawn as a facts label. It shows the status words this list uses, not the status itself, so it carries no date | |

## Rules for these images

- **No image says what day it is.** A diagram shows dated events and, in its footer, the latest FCC action it covers. It is redrawn when the program changes, not when time passes. The reasoning is in [MAINTAINING.md](../MAINTAINING.md).
- **State is shown with an icon and a word**, never with colour alone: a check mark for final or done, an exclamation mark for proposed or conditional, an empty ring for pending.
- **The U.S. Cyber Trust Mark logo is not used.** The FCC states that the logo may not be used without its prior express written consent.
- **The text in an image is also in the pages.** Each image has alternative text where it is embedded, and the same facts appear as text or as a table nearby.

## How the images are made

The sources are plain HTML files in [`src/`](src/) that share one style sheet, `src/diagram.css`. Each file is rendered to a PNG at twice its nominal width of 1200 pixels, and the empty space below the content is trimmed.

To render all images, with a Chromium-based browser and the Pillow package installed:

```
python3 tools/render_images.py
```

To change an image, edit the HTML file, render it again, and check the result by eye for overflowing or overlapping text. The coverage line in the footer of every diagram is written once, at the top of `src/diagram.css`.

The preview card has its own source, `social-card.html` in this folder. It is rendered at 1280 x 640 without scaling, the size GitHub recommends for a repository's social preview.
