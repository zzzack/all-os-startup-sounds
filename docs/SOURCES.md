# Sources

Every sound in this repository was taken from a checkable preservation source and
verified before inclusion (duration in all cases; MD5 hashes where the source
provided original system files). No sound was re-created, synthesised, or taken
from an unattributed re-upload.

## Windows — `audio/windows/`

- **Source:** GitHub repository `MCPlayer2015/all-windows-sounds`, which organises
  the original Windows system sound files by version.
- **Selection:** For each Windows version, the startup / logon representative file
  was selected after comparing duration and MD5 against known originals.
- **Cross-checks recorded during selection:**
  - The `The Microsoft Sound` file in Windows 2000 Beta 3 is byte-identical to the
    Windows 95 file (MD5 `24addf66…`) — the beta still shipped the 95 sound.
  - Windows 2000 logon and Windows Me's Microsoft Sound share a duration and melodic
    origin but have different MD5s (`99f3071d…` vs `e6f9dc85…`) — different masters,
    so both are included.
  - The Windows XP startup sound (MD5 `dde597ff…`) matches an extraction from a
    Tomato Garden 2.3 disc image made independently of this collection.
  - Windows 7's `Startup.wav` is byte-identical to Windows 8's (MD5 `ce1eb485…`).
  - `Windows Logon.wav` is byte-identical across Windows 8, 10, and 11
    (MD5 `35922ece…`) — one file covers all three.
  - The Vista startup sound normally lives inside `imageres.dll`; a mislabelled
    file circulating in another compilation (whose MD5 matches a Samsung theme
    logon sound) was identified and **not** used.

## Mac & Apple — `audio/mac-and-apple/`

- **Source (entries 01–11):** *Computer and Console Boot Sounds Compilation*,
  Internet Archive — per-machine recordings. That compilation padded each chime
  to roughly 2.71 s including silence; this is documented in the README so the
  uniform durations are not mistaken for identical sounds.
- **Source (entry 12):** Wikimedia Commons, `MacStartupChime.ogg` — a clean,
  unpadded recording of the 1998–2016 F-sharp major chime. The original OGG is
  kept alongside the MP3/WAV conversions.

## Other Computer OS — `audio/other-os/`

- **Ubuntu 12.04 login:** Internet Archive item for the Ubuntu 12.04 startup
  sound; original WAV kept.
- **Amiga CD32, SGI Indy, SGI O2:** *Computer and Console Boot Sounds
  Compilation*, Internet Archive.

## Game Consoles — `audio/consoles/`

- **Source:** *Computer and Console Boot Sounds Compilation*, Internet Archive,
  for all ten entries.

## Verification

- SHA-256 for every file: `SHA256SUMS.txt` (repository root).
- Full per-file metadata (codec, sample rate, channels, duration, size, hash):
  `catalog.csv` / `catalog.json`.
- Decode test: `scripts/verify.sh` runs every file through FFmpeg.
