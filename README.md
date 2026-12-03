# BLACK for PS Vita

**BLACK (2006) running natively on the PS Vita. No emulator.**

🇧🇷 [Leia em português](LEIAME.md) · ⬇️ [Download the latest version](https://github.com/HenryKun55/black-vita/releases/latest)

Made with love by **HenryKun55**, based on [XBE Recomp](https://github.com/TGP482/XboxXBE-Recomp) by **TGP482**.

> [!IMPORTANT]
> **No game files are included.** You need your own copy of BLACK for the original Xbox (USA version).

> [!WARNING]
> This is an **early test version**. The speed improvements are still off by default, and only part of the game has been
> played on a real Vita.

## What you need

| | |
|---|---|
| 🎮 **Console** | PS Vita or PS TV with HENkaku or h-encore |
| ⚙️ **Setting** | *Enable Unsafe Homebrew* turned on (Settings > HENkaku Settings) |
| 📦 **Installer** | VitaShell |
| 🧩 **Shader file** | `libshacccg.suprx` in `ur0:data/` (the ShaRKBR33D app installs it) |
| 💿 **Game** | Your own copy of BLACK, Xbox, USA |
| 💾 **Space** | About 2 GB free |

## How to install

1. **Download** `black.vpk` from [the latest version](https://github.com/HenryKun55/black-vita/releases/latest).
2. **Install it** with VitaShell.
3. **Extract your disc image** on a PC. You need:
   - `default.xbe`
   - `GlobData.bin`
   - the folders `chars`, `data`, `export`, `language`, `levels`, `sound` and `videos`
4. **Copy everything** to `ux0:data/black/game/` on the Vita.
5. **Open BLACK** and play!

Your folder should look like this:

```
ux0:data/black/game/
├── default.xbe
├── GlobData.bin
├── chars/
├── data/
├── export/
├── language/
├── levels/
├── sound/
└── videos/
```

The first minutes stutter while the Vita prepares the graphics. It is saved for next time.

## Controls

| Button | Action |
|---|---|
| Left stick / right stick | Move / look |
| **R** | Fire |
| **L** (one tap) | Aim; tap again to stop |
| **△** | Grenade |
| **✕** / **○** / **□** | Reload / melee / pick up or interact |
| **L + □** | Crouch |
| **L + △** | Suppressor |
| **← / →** | Change weapon |
| **↑ / ↓** | Fire mode or scope zoom / health pack |
| **L + ↓** | Next music track |
| **START / SELECT** | Pause / objectives |

Don't like it? Change every button in **Options > Controller**. Touch and gyro are there too, and come turned off.

## Updates

The game checks for a new version when it opens. **✕ installs it, ○ skips it.** Your saves and game files are kept.

- **Check by hand or turn it off:** Options > Recomp Settings > About.
- **Something failed?** The reason is in `ux0:data/black/update/update.log`. You can always install the new `black.vpk`
  with VitaShell.

## Languages

English, French, German, Italian and Spanish, the ones your copy of the game has. Brazilian Portuguese is in the works.

## Credits

- **TGP482**: [XBE Recomp](https://github.com/TGP482/XboxXBE-Recomp) and the
  [BLACK PC port](https://github.com/TGP482/BLACK-XBERecomp). **Without that work, this would not exist.**
- **HenryKun55**: the PS Vita port.
- **VitaSDK, vitaShaRK and the Vita homebrew community**, curl, OpenSSL, zlib, libpng, toml++ and the Oswald font.

## Licences and rights

- **XBE Recomp SDK:** MIT, Copyright (c) 2026 TGP482. The text is inside the `.vpk`, in `licenses/`.
- **BLACK PC port:** it has no licence file. Its code belongs to TGP482, and this project adds no licence to it.
- **Other libraries:** see `licenses/THIRD_PARTY.txt` inside the `.vpk`.
- **The game:** BLACK is (c) Electronic Arts Inc. The program in the `.vpk` is made by translating the code of the game,
  and the menu pictures come from its cover. The levels, sounds and videos are not included.

This project has no connection with Electronic Arts, Criterion or Sony.
