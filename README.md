# Memoratoare pentru clasele primare

A Python generator for six printable study booklets in Romanian, from age five to fourth grade. Each A5 page explains one idea with a rule, a drawing and the mistake children usually make.

| Age 5 to 6 | First grade |
| --- | --- |
| ![Order of numbers on a train](docs/grupa-mare.jpg) | ![Subtraction with borrowing](docs/clasa1.jpg) |
| **Third grade** | **Fourth grade** |
| ![Coordinates on a grid](docs/clasa3.jpg) | ![Perimeter and area](docs/clasa4.jpg) |

## How it works

- **Pages are data.** Each grade lists its rules, examples and common mistakes.
- **Drawings are code.** Clocks, fractions, number lines and animals are SVG, so their numbers match the page.
- **The build checks itself** for text that leaves the page and for repeated drawings.
- **Output is a PDF** for double-sided A5 printing with a spiral binding.

## Build

```bash
pip install -r requirements.txt
python -X utf8 build_clasa1_ro.py
```

Fonts: Fraunces and Inter, under the SIL Open Font License. The build prints through Google Chrome. Its path is set at the top of `book_builder.py` and `build_clasa2_ro.py`. The `upgrade_*` and `propagate_*` scripts were used once while drawing the pages and are kept for reference.

The booklets carry the SmartyClub name because they were made for children at [SmartyKids Târgu Mureș](https://startcurs.ro).

## License

Code under MIT. Lessons, texts and images under CC BY-NC-SA 4.0. Details in [LICENSE-CONTENT.md](LICENSE-CONTENT.md).

## Author

Designed by [Cristian Belean](https://cristianbelean.ro) and built with Claude Code and Codex.
