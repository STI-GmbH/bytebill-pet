# Installation

Bytebill is provided in two formats because the local desktop pet format and the current web upload format use different atlas heights.

## Desktop app and compatible Codex CLI installations

Install the complete `pet/bytebill` directory under `$CODEX_HOME/pets`.

### Windows PowerShell

From the repository root:

```powershell
$codexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $HOME ".codex" }
$destination = Join-Path $codexHome "pets\bytebill"
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Copy-Item -Recurse -Force "pet\bytebill\*" $destination
```

### macOS and Linux

From the repository root:

```bash
CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
mkdir -p "$CODEX_HOME/pets/bytebill"
cp -R pet/bytebill/. "$CODEX_HOME/pets/bytebill/"
```

After copying the files:

1. Open **Settings > Pets** in the desktop app.
2. Select **Refresh**.
3. Choose **Bytebill**.
4. Enter `/pet`, or select **Wake Pet** from the command menu.

The installed directory must contain both files together:

```text
bytebill/
├── pet.json
└── spritesheet.webp
```

## ChatGPT web upload

Use [`dist/web/bytebill-upload.webp`](../dist/web/bytebill-upload.webp). It is a transparent 1536 × 1872 WebP containing the nine standard animation rows.

1. Open **Settings > Personalization > Pet > Select pet**.
2. Select **Upload pet**.
3. Choose `bytebill-upload.webp`.

The web artifact intentionally omits the desktop-only v2 look-direction rows and neutral slot.

## Remove Bytebill

Delete the local `$CODEX_HOME/pets/bytebill` directory, then refresh **Settings > Pets**. Web uploads can be deleted from the same web pet settings used to upload them.

## Compatibility notes

- The desktop package uses `spriteVersionNumber: 2` and an 8 × 11 atlas.
- The web upload uses the documented 8 × 9 upload format and is below the 20 MiB limit.
- Custom desktop pets are stored locally and do not automatically sync to ChatGPT web.
- Pet support and UI labels can vary by account, workspace, and Codex surface.

For current product behavior, see the official [Pets documentation](https://learn.chatgpt.com/docs/pets).
