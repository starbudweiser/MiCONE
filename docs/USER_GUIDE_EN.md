# MiCONE: user guide

Version 2.2.5 · macOS 14 or later · DESKTOP MAC TOOLKIT

MiCONE turns an image into a macOS icon (`.ICNS`) set on the dark background of macOS 27 icons, so the system does not add a white plate behind transparent or non-square PNGs. It also makes Finder-style folder icons.

## Install

Download `MiCONE.zip` from the [latest release](https://github.com/starbudweiser/MiCONE/releases/latest), unzip it and move `MiCONE.app` to Applications. The app is Developer ID signed and notarized by Apple.

## Make an icon

1. Open an image (⌘O), drag it into the window or drop it on the Dock icon. Formats: PNG, JPG, JPEG, WEBP, SVG, HEIC, TIFF, GIF, BMP, ICNS.
2. Pick the type, "Application" or "Folder".
3. Set the background, artwork and effects. The preview also shows the 128, 64, 32 and 16 px sizes.
4. Click "Create the .ICNS". The original image is not modified.

![The main window](img/main-en.png)

## Settings

| Setting | What it does |
|---|---|
| Background | Dark (macOS 27), Graphite, Night, Light or a custom colour |
| Solid colour | a single colour, no gradient |
| Artwork | fit inside the shape or fill the shape (photo) |
| Size | 20 to 100% (72% by default), in "Fit" mode |
| Vertical offset | −20 to +20%, in "Fit" mode |
| Trim transparent margins | crops the image before placing it |
| Automatic cut-out | removes an icon plate or isolates the subject (Apple Vision), otherwise erases the background touching the edges; everything runs on your Mac |
| Glass highlight, shadows | light rim and top light; shadow under the artwork ("Fit" mode) or around the icon |

Settings are kept from one launch to the next.

## Folder icons

Colours: Blue, Graphite, Night, Light or custom. "Symbol engraved in the folder" turns the image into an engraving; a simple silhouette works best. "Apply to a folder…" sets the icon on the folder you choose.

![A folder icon](img/dossier-en.png)

## Save and send

- The `.ICNS` holds every size from 16 to 1024 px. A checkbox adds the 1024 px PNG.
- "Send to iCONIQ" (iCONIQ installed): enter a name and pick a collection, "MiCONE" by default. Sending again from the same image updates the icon. Nothing is sent automatically.

## Create with AI

Open the window with "Create with AI…" (⌘N).

| Service | Access |
|---|---|
| Free AI (Pollinations) | no sign-up; without a key, a small logo is added and you get at most one image every 45 s |
| Hugging Face | free key |
| Google Gemini | API key |
| OpenAI | API key |

Styles: glossy 3D, flat minimalist, white glyph or flat vector. Send with ⌘↩, then refine: Gemini and OpenAI edit the last image, the other two services replay the conversation with the same seed. "Use this image" saves it to `~/Pictures/MiCONE` and loads it into the main window.

Keys are stored in the macOS Keychain. Your requests go to the service you chose, and to Google Translate if "Translate my request into English" is ticked.

![The AI creation window](img/ia-en.png)

## Command line

```bash
MiCONE.app/Contents/MacOS/MiCONE --cli image.png [more…]
```

Options: `--sortie DIR`, `--fond sombre|graphite|nuit|clair|perso`, `--couleur #rrggbb`, `--taille 72`, `--remplir`, `--sans-verre`, `--dossier`, `--fond-dossier bleu|graphite|nuit|clair|#rrggbb`, `--grave`, `--sans-grave`, `--detourer`, `--appliquer DIR` (one image only), `--png`.

## Updates and appearance

The ⚙ menu lets you check for updates, install them automatically (on by default), launch iCONIQ after sending and choose the appearance, Dark or Sand. The check runs at launch, at most once a day, and nothing is installed while an image is loaded: the update is offered to you instead. After an automatic installation the app relaunches, without taking focus if you were not using it.

The interface follows the Mac's language: English, French, Spanish or Italian (English otherwise).

## Help and license

Problems and ideas: [GitHub Issues](https://github.com/starbudweiser/MiCONE/issues). MIT license, © 2026 Starbudweiser, software provided as is.
