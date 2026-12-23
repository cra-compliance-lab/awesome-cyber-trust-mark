# Diagrams and images

Explanatory diagrams for [Awesome Cyber Trust Mark](../README.md). They are licensed under CC BY 4.0, like the rest of the original material in this repository. You may reuse them, for example in a presentation, with attribution and a link to this repository.

| Image | What it shows | Chinese version |
|---|---|---|
| `how-it-works.png` | Who does what in the program, the path of a product, and the state of each part | `how-it-works.zh-Hant.png` |
| `timeline.png` | What has happened since 2023 and what still has to happen before the first label | `timeline.zh-Hant.png` |
| `what-is-certified.png` | What the program covers: what counts as the "IoT product", examples of covered products, what is outside the product, and what is not covered. Every statement is backed by an official quotation in [`docs/scope.md`](../docs/scope.md) | `what-is-certified.zh-Hant.png` |
| `social-card.png` | Preview image for links to this repository (1200 x 627) | |

## Rules for these images

- **Every image carries the date it describes.** The program changes; an image without a date becomes wrong without anyone noticing. When a fact changes, update the image and its date.
- **State is shown with an icon and a word**, never with colour alone: a check mark for final or done, an exclamation mark for proposed or conditional, an empty ring for pending.
- **The U.S. Cyber Trust Mark logo is not used.** The FCC states that the logo may not be used without its prior express written consent.
- **The text in an image is also in the pages.** Each image has alternative text where it is embedded, and the same facts appear as text or as a table nearby.

## How the images are made

The sources are plain HTML files in [`src/`](src/) that share one style sheet, `src/diagram.css`. Each file is rendered to a PNG at twice its nominal width of 1200 pixels, and the empty space below the content is trimmed.

One way to render a file, with a Chromium-based browser:

```
chrome --headless --hide-scrollbars --window-size=1200,2200 \
       --force-device-scale-factor=2 \
       --screenshot=how-it-works.png src/how-it-works.html
```

To change an image, edit the HTML file, render it again, and check the result by eye for overflowing or overlapping text.
