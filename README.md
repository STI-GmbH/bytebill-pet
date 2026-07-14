# Bytebill

[![Validate pet](https://github.com/STI-GmbH/bytebill-pet/actions/workflows/validate.yml/badge.svg)](https://github.com/STI-GmbH/bytebill-pet/actions/workflows/validate.yml)

![Bytebill idle animation](assets/bytebill-preview.gif)

Bytebill is a compact cyberpunk platypus built as an animated custom pet for Codex. Its dark graphite armor, vivid magenta accents, cyan visor eyes, and circuit-board tail remain readable at the app's native pet size.

## Packages

| Package | Path | Format | Intended use |
| --- | --- | --- | --- |
| Desktop v2 | [`pet/bytebill`](pet/bytebill) | 1536 × 2288 WebP plus `pet.json` | Local Codex desktop app and compatible Codex CLI installations |
| Web upload | [`dist/web/bytebill-upload.webp`](dist/web/bytebill-upload.webp) | 1536 × 1872 transparent WebP | **Upload pet** in ChatGPT web settings |

The desktop package includes all nine standard animation rows and 16 clockwise look directions. The web upload contains the nine standard rows required by the current upload format.

## Install

Copy the complete [`pet/bytebill`](pet/bytebill) directory to `$CODEX_HOME/pets/bytebill`, then refresh the pet list in **Settings > Pets**. On a default Windows installation, `$CODEX_HOME` is usually `%USERPROFILE%\.codex`.

See [Installation](docs/INSTALLATION.md) for Windows, macOS, Linux, web upload, and removal instructions.

## Preview

- [Full animation contact sheet](assets/contact-sheet.png)
- [Look-direction review sheet](assets/look-directions.png)

## Validate

The validator requires Python 3.10 or newer and Pillow:

```bash
python -m pip install Pillow
python scripts/validate_pet.py --desktop pet/bytebill --web dist/web/bytebill-upload.webp --scan-root .
```

It verifies manifest fields, dimensions, transparency, populated and unused cells, the web upload size limit, and accidental absolute paths in tracked JSON files. GitHub Actions runs the same validation for every push and pull request.

See [Quality assurance](docs/QUALITY-ASSURANCE.md) for the release evidence and reviewed warnings.

## Repository layout

```text
assets/                 Preview and QA images
dist/web/               Upload-ready 8 × 9 web artifact
docs/                   Installation and QA documentation
pet/bytebill/           Installable 8 × 11 desktop package
scripts/                Portable validation tooling
.github/workflows/      Continuous validation and tagged releases
```

## Release process

Tags matching `v*` run validation and create a GitHub Release containing:

- a ZIP with the complete desktop package;
- the web-upload WebP; and
- SHA-256 checksums.

Version history is recorded in [CHANGELOG.md](CHANGELOG.md).

## License

Code and documentation are available under the MIT License. Bytebill artwork and derived visual assets are available under CC BY 4.0. See [LICENSE](LICENSE) for attribution and details.

## Disclaimer

Bytebill and all included files are provided **as is**, without warranties or guarantees of any kind. To the fullest extent permitted by applicable law, STI GmbH and the contributors are not liable for claims, damages, losses, or other liability arising from the package or its use. See [LICENSE](LICENSE) for the full terms.

Pet behavior and availability can vary by Codex surface. Refer to the official [Pets documentation](https://learn.chatgpt.com/docs/pets) for current product guidance.
