# All-OS Startup Sounds

A verified collection of **37 classic startup sounds** — 76 audio files in total — covering Microsoft Windows, Apple Macintosh, other computer operating systems, and (as a bonus) game consoles.

Every sound is provided as an **MP3 (192 kbps)** for easy listening, plus the **original audio file** (usually WAV). Two sounds keep an additional original format: Windows 11 (M4A) and the 1998–2016 Mac chime (OGG).

> **Copyright notice:** All sounds in this repository are the property of their respective rights holders (Microsoft, Apple, Canonical, SGI, Sony, Nintendo, Sega, and others). They are collected here for **archival, research, and personal listening purposes only**. No licence is granted for the audio files — see [NOTICE.md](NOTICE.md). The documentation and scripts in this repository are released under the MIT Licence — see [LICENSE](LICENSE).

## Contents

| Section | Sounds | Folder |
|---|---:|---|
| Windows | 11 | [`audio/windows/`](audio/windows/) |
| Mac & Apple | 12 | [`audio/mac-and-apple/`](audio/mac-and-apple/) |
| Other computer OS | 4 | [`audio/other-os/`](audio/other-os/) |
| Bonus: game consoles | 10 | [`audio/consoles/`](audio/consoles/) |
| **Total** | **37** | **76 files** |

Machine-readable index: [`catalog.csv`](catalog.csv) / [`catalog.json`](catalog.json) · Checksums: [`SHA256SUMS.txt`](SHA256SUMS.txt) · Sources: [`docs/SOURCES.md`](docs/SOURCES.md) · What is *not* included, and why: [`docs/MISSING.md`](docs/MISSING.md)

## Scope and editorial rules

- "All OS" means: every operating system that **has a distinct startup sound and for which a verifiable file could be found**. Systems without a startup sound are not padded out with fakes — see `docs/MISSING.md`.
- Windows 1.0 / 2.x had no real startup music (only a PC-speaker beep), so the Windows line starts with Windows 3.x's *TADA*.
- Mac startup chimes differ **by machine ROM, not by macOS version**, so the Mac line is ordered by machine and year.
- The console section is a bonus. Consoles are not computer operating systems and are kept in a separate folder on purpose.
- Files were selected only after checking duration and, where the source provided them, MD5 hashes against the original system files. Known duplicates are documented instead of being listed twice (see the notes for Windows 95 / 2000 Beta 3, Windows 2000 / Me, Windows 7 / 8, and Windows 8 / 10 / 11).

## 1. Windows (11 sounds)

| # | Sound | Year | Duration | Files | Notes |
|---|---|---:|---:|---|---|
| 1 | Windows 3.x — TADA | 1992 | 1.26 s | [MP3](audio/windows/01-windows-3x-1992-tada.mp3) · [WAV](audio/windows/01-windows-3x-1992-tada.wav) | TADA.WAV — the first proper Windows startup sound. |
| 2 | Windows 95 — The Microsoft Sound | 1995 | 6.12 s | [MP3](audio/windows/02-windows-95-1995-the-microsoft-sound.mp3) · [WAV](audio/windows/02-windows-95-1995-the-microsoft-sound.wav) | Composed by Brian Eno. The identically named file in Windows 2000 Beta 3 is byte-identical to this file (MD5 24addf66…), so the beta is not listed separately. |
| 3 | Windows NT 4.0 — Logon | 1996 | 9.97 s | [MP3](audio/windows/03-windows-nt4-1996-logon.mp3) · [WAV](audio/windows/03-windows-nt4-1996-logon.wav) | The NT 4.0 logon sound serves as its startup representative. |
| 4 | Windows 98 — The Microsoft Sound | 1998 | 7.86 s | [MP3](audio/windows/04-windows-98-1998-the-microsoft-sound.mp3) · [WAV](audio/windows/04-windows-98-1998-the-microsoft-sound.wav) | The 1998 re-arrangement of The Microsoft Sound. |
| 5 | Windows 2000 — Logon | 2000 | 5.51 s | [MP3](audio/windows/05-windows-2000-2000-logon.mp3) · [WAV](audio/windows/05-windows-2000-2000-logon.wav) | Windows 2000 logon sound. |
| 6 | Windows Me — The Microsoft Sound | 2000 | 5.51 s | [MP3](audio/windows/06-windows-me-2000-the-microsoft-sound.mp3) · [WAV](audio/windows/06-windows-me-2000-the-microsoft-sound.wav) | Same duration and melodic origin as the Windows 2000 logon sound, but a different master/encoding (MD5 e6f9dc85… vs 99f3071d…), so both are kept. |
| 7 | Windows XP — Startup | 2001 | 4.81 s | [MP3](audio/windows/07-windows-xp-2001-startup.mp3) · [WAV](audio/windows/07-windows-xp-2001-startup.wav) | Original Microsoft XP startup sound (MD5 dde597ff…), verified against an extraction from a Tomato Garden 2.3 image. Modified XP distributions used a different sound set. |
| 8 | Windows Vista — Startup | 2006 | 4.99 s | [MP3](audio/windows/08-windows-vista-2006-startup.mp3) · [WAV](audio/windows/08-windows-vista-2006-startup.wav) | The Vista startup sound was embedded in imageres.dll, not in the Media folder; the 0.22 s click file of the same name in Media is not included. |
| 9 | Windows 7 — Startup | 2009 | 4.12 s | [MP3](audio/windows/09-windows-7-2009-startup.mp3) · [WAV](audio/windows/09-windows-7-2009-startup.wav) | Byte-identical to the Windows 8 Startup.wav in the source repository (MD5 ce1eb485…); Windows 7 and 8 shared this file. Same melodic family as Vista, different master. |
| 10 | Windows 8 / 10 / 11 — Shared Logon | 2012 | 4.36 s | [MP3](audio/windows/10-windows-8-10-11-shared-logon.mp3) · [WAV](audio/windows/10-windows-8-10-11-shared-logon.wav) | The Windows Logon.wav file is byte-identical across Windows 8, 10 and 11 (MD5 35922ece…), so a single copy covers all three. |
| 11 | Windows 11 — Startup Sound | 2021 | 3.05 s | [M4A](audio/windows/11-windows-11-2021-startup-sound.m4a) · [MP3](audio/windows/11-windows-11-2021-startup-sound.mp3) · [WAV](audio/windows/11-windows-11-2021-startup-sound.wav) | The new Windows 11 startup sound. The original file is M4A; MP3 and WAV conversions are also included. |

## 2. Mac & Apple (12 sounds)

Mac chimes in this section (except #12) come from per-machine recordings in the *Computer and Console Boot Sounds Compilation*. That compilation padded each short chime to about 2.71 s including silence, so most durations read 2.71 s — the pitch and timbre are what distinguish them. Entry #12 is the same F-sharp chord without padding, for comparison.

| # | Sound | Year | Duration | Files | Notes |
|---|---|---:|---:|---|---|
| 1 | Apple IIc (1984) | 1984 | 2.71 s | [MP3](audio/mac-and-apple/01-apple-iic-1984.mp3) · [WAV](audio/mac-and-apple/01-apple-iic-1984.wav) | Square-wave beep era. |
| 2 | Apple IIgs (1986) | 1986 | 2.71 s | [MP3](audio/mac-and-apple/02-apple-iigs-1986.mp3) · [WAV](audio/mac-and-apple/02-apple-iigs-1986.wav) |  |
| 3 | Macintosh SE (1987) | 1987 | 2.71 s | [MP3](audio/mac-and-apple/03-macintosh-se-1987.mp3) · [WAV](audio/mac-and-apple/03-macintosh-se-1987.wav) |  |
| 4 | Macintosh II (1987) | 1987 | 2.71 s | [MP3](audio/mac-and-apple/04-macintosh-ii-1987.mp3) · [WAV](audio/mac-and-apple/04-macintosh-ii-1987.wav) | Mark Lentczner's C-major arpeggiated chord — the start of the Mac chord era. |
| 5 | Macintosh LC (1990) | 1990 | 2.71 s | [MP3](audio/mac-and-apple/05-macintosh-lc-1990.mp3) · [WAV](audio/mac-and-apple/05-macintosh-lc-1990.wav) | Jim Reekes' F-major chime. |
| 6 | Macintosh Quadra 700/800 (1991) | 1991 | 2.71 s | [MP3](audio/mac-and-apple/06-macintosh-quadra-1991.mp3) · [WAV](audio/mac-and-apple/06-macintosh-quadra-1991.wav) | C-major chord by Jim Reekes, made on a Korg Wavestation EX. |
| 7 | Macintosh Quadra AV (1993) | 1993 | 2.71 s | [MP3](audio/mac-and-apple/07-macintosh-quadra-av-1993.mp3) · [WAV](audio/mac-and-apple/07-macintosh-quadra-av-1993.wav) | The source version of the famous 'bong' sound. |
| 8 | Power Macintosh (1994) | 1994 | 2.71 s | [MP3](audio/mac-and-apple/08-power-macintosh-1994.mp3) · [WAV](audio/mac-and-apple/08-power-macintosh-1994.wav) | 12-string guitar strum (Stanley Jordan) family. |
| 9 | Power Macintosh Upgrade Card (1994) | 1994 | 2.71 s | [MP3](audio/mac-and-apple/09-power-macintosh-card-1994.mp3) · [WAV](audio/mac-and-apple/09-power-macintosh-card-1994.wav) |  |
| 10 | Power Macintosh PCI (1995) | 1995 | 2.71 s | [MP3](audio/mac-and-apple/10-power-macintosh-pci-1995.mp3) · [WAV](audio/mac-and-apple/10-power-macintosh-pci-1995.wav) | Low-pitched variant of the bong, used until the iMac G3. |
| 11 | Mac OS 9 / iMac G3 era (1998) | 1998 | 2.71 s | [MP3](audio/mac-and-apple/11-mac-os-9-imac-g3-era-1998.mp3) · [WAV](audio/mac-and-apple/11-mac-os-9-imac-g3-era-1998.wav) | F-sharp major chord — broadly unified from this point until 2016. |
| 12 | Mac 1998–2016 — F-sharp Chime (clean version) | 1998 | 2.36 s | [MP3](audio/mac-and-apple/12-mac-1998-2016-fsharp-chime.mp3) · [WAV](audio/mac-and-apple/12-mac-1998-2016-fsharp-chime.wav) · [OGG](audio/mac-and-apple/12-mac-1998-2016-fsharp-chime-wikimedia.ogg) | Clean version of the same F-sharp chord, without the padding used in the Boot Sounds Compilation recordings. Original OGG from Wikimedia is also included. |

## 3. Other Computer OS (4 sounds)

| # | Sound | Year | Duration | Files | Notes |
|---|---|---:|---:|---|---|
| 1 | Ubuntu 12.04 — Login | 2012 | 6.18 s | [MP3](audio/other-os/01-ubuntu-12.04-login.mp3) · [WAV](audio/other-os/01-ubuntu-12.04-login.wav) | The classic Ubuntu login sound (drums + melody). |
| 2 | Amiga CD32 / AmigaOS (1993) | 1993 | 10.05 s | [MP3](audio/other-os/02-amiga-cd32-amigaos-1993.mp3) · [WAV](audio/other-os/02-amiga-cd32-amigaos-1993.wav) |  |
| 3 | SGI Indy / IRIX (1993) | 1993 | 2.11 s | [MP3](audio/other-os/03-sgi-indy-irix-1993.mp3) · [WAV](audio/other-os/03-sgi-indy-irix-1993.wav) |  |
| 4 | SGI O2 / IRIX (1996) | 1996 | 1.01 s | [MP3](audio/other-os/04-sgi-o2-irix-1996.mp3) · [WAV](audio/other-os/04-sgi-o2-irix-1996.wav) |  |

## 4. Bonus: Game Consoles (10 sounds)

Not computer operating systems — included as a bonus, in their own folder.

| # | Sound | Year | Duration | Files | Notes |
|---|---|---:|---:|---|---|
| 1 | PlayStation 2 (2000) | 2000 | 13.23 s | [MP3](audio/consoles/01-playstation-2-2000.mp3) · [WAV](audio/consoles/01-playstation-2-2000.wav) | Bonus section — game consoles, not computer operating systems. |
| 2 | PSP (2004) | 2004 | 6.33 s | [MP3](audio/consoles/02-psp-2004.mp3) · [WAV](audio/consoles/02-psp-2004.wav) | Bonus section — game consoles. |
| 3 | Xbox (2001) | 2001 | 8.67 s | [MP3](audio/consoles/03-xbox-2001.mp3) · [WAV](audio/consoles/03-xbox-2001.wav) | Bonus section — game consoles. |
| 4 | Xbox 360 (2005) | 2005 | 6.51 s | [MP3](audio/consoles/04-xbox-360-2005.mp3) · [WAV](audio/consoles/04-xbox-360-2005.wav) | Bonus section — game consoles. |
| 5 | GameCube (2001) | 2001 | 5.54 s | [MP3](audio/consoles/05-gamecube-2001.mp3) · [WAV](audio/consoles/05-gamecube-2001.wav) | Bonus section — game consoles. |
| 6 | Dreamcast (1998) | 1998 | 8.77 s | [MP3](audio/consoles/06-dreamcast-1998.mp3) · [WAV](audio/consoles/06-dreamcast-1998.wav) | Bonus section — game consoles. |
| 7 | Sega Saturn — NTSC (1994) | 1994 | 8.76 s | [MP3](audio/consoles/07-sega-saturn-ntsc-1994.mp3) · [WAV](audio/consoles/07-sega-saturn-ntsc-1994.wav) | Bonus section — game consoles. |
| 8 | Nintendo DS (2004) | 2004 | 1.96 s | [MP3](audio/consoles/08-nintendo-ds-2004.mp3) · [WAV](audio/consoles/08-nintendo-ds-2004.wav) | Bonus section — game consoles. |
| 9 | Master System (1985) | 1985 | 2.69 s | [MP3](audio/consoles/09-master-system-1985.mp3) · [WAV](audio/consoles/09-master-system-1985.wav) | Bonus section — game consoles. |
| 10 | Mega Drive (1988) | 1988 | 2.71 s | [MP3](audio/consoles/10-mega-drive-1988.mp3) · [WAV](audio/consoles/10-mega-drive-1988.wav) | Includes the sung 'SE-GA' logo sound. Bonus section — game consoles. |

## Listen in the browser

Open [`index.html`](index.html) locally, or enable GitHub Pages for this repository, to browse and play every sound from a single page. All playback uses the MP3 files in this repository; no external assets are loaded.

## Verify your copy

```sh
# macOS / Linux
sha256sum -c SHA256SUMS.txt        # Linux
shasum -a 256 -c SHA256SUMS.txt    # macOS
```

Every audio file was also decode-tested with FFmpeg before publication. To re-check decoding and regenerate the catalogue:

```sh
bash scripts/verify.sh
python3 scripts/generate_catalog.py
```

## Repository layout

```
.
├── README.md            # This file
├── index.html           # Single-page player (GitHub Pages ready)
├── catalog.csv          # Machine-readable index (one row per file)
├── catalog.json         # Same index as JSON
├── SHA256SUMS.txt       # SHA-256 for every audio file
├── NOTICE.md            # Copyright holders and takedown contact
├── LICENSE              # MIT — documentation and scripts only, NOT the audio
├── docs/
│   ├── SOURCES.md       # Where each group of sounds came from
│   └── MISSING.md       # Sounds that were looked for and deliberately not included
├── scripts/
│   ├── verify.sh        # Decode-test every audio file + verify checksums
│   └── generate_catalog.py
└── audio/
    ├── windows/         # 11 sounds
    ├── mac-and-apple/   # 12 sounds
    ├── other-os/        # 4 sounds
    └── consoles/        # 10 sounds (bonus)
```

## Contributing

Corrections are welcome — especially a verifiable source for a sound listed in `docs/MISSING.md`. Please open an issue or pull request with:

1. The sound and the machine / OS version it belongs to.
2. A source that can be checked (an original system file, an official archive, or a reputable preservation collection).
3. Duration and hash of the file you are proposing.

Please do not submit re-creations, remixes, or files of unknown origin presented as originals.
