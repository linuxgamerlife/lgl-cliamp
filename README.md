<div align="center">

# LGL Cliamp

**A customized build of cliamp, shaped for the LinuxGamerLife setup.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](../LICENSE)
[![Go](https://img.shields.io/badge/Go-1.26-blue?logo=go&logoColor=white)](https://go.dev)
[![Upstream](https://img.shields.io/badge/Upstream-bjarneo%2Fcliamp-purple?logo=github)](https://github.com/bjarneo/cliamp)
[![AI Disclaimer](https://img.shields.io/badge/AI-Disclaimer-orange)](https://github.com/linuxgamerlife/linuxgamerlife#ai-transparency)

</div>

---

## Overview

LGL Cliamp is a Fedora-tested LinuxGamerLife fork of [cliamp](https://github.com/bjarneo/cliamp), a retro terminal music player inspired by Winamp. It retains the upstream player's local and streaming playback, provider integrations, equalizer, visualizers, playlists, plugins, and remote-control support while adding focused interface and visualizer customizations.

- Upstream functionality remains intact unless a fork-specific change is documented
- Original visualizers are preserved when variants are added
- Fork-only work is tracked separately in the [LGL changelog](CHANGELOG.md)

---

## AI Disclaimer

The modifications specific to this fork were developed with heavy assistance
from large language model (LLM) coding tools. LLM-assisted code can contain
incorrect assumptions, subtle defects, or security issues and should be
reviewed accordingly.

See the [LinuxGamerLife AI Disclaimer](https://github.com/linuxgamerlife/linuxgamerlife#ai-transparency)
for the maintainer's full statement on the use of AI-assisted development.

---

## Install on Fedora

LGL Cliamp is packaged separately so it can be installed alongside the
upstream `cliamp` binary:

```bash
sudo dnf copr enable linuxgamerlife/lgl-cliamp
sudo dnf install lgl-cliamp
```

Launch it from the application menu or run:

```bash
lgl-cliamp
```

The packages can coexist, but both builds currently share cliamp's config
directory, IPC socket, and media-control identity. Avoid running `cliamp` and
`lgl-cliamp` simultaneously.

---

## Build from Source

### Fedora prerequisites

```bash
sudo dnf install golang make alsa-lib-devel libvorbis-devel flac-devel
```

### Clone and build

```bash
git clone git@github.com:linuxgamerlife/lgl-cliamp.git
cd lgl-cliamp
make build BINARY=lgl-cliamp
```

Run the local build:

```bash
./lgl-cliamp
```

Optional runtime dependencies:

```bash
sudo dnf install ffmpeg-free yt-dlp
```

- `ffmpeg-free` adds support for additional formats available in Fedora's FFmpeg build.
- `yt-dlp` enables supported online media providers including YouTube and SoundCloud.

---

## LGL Changes

| Area | Change |
|---|---|
| **Visualizers** | Added `ClassicPeakMirror`, with bass frequencies in the center and high frequencies at both outer edges |
| **Interface** | Added an `Alt+V` minimal full-screen view with track details, playback time/status, visualizer, and seek bar |
| **Responsive layout** | Removed the enforced minimum terminal size; content clips to the available rectangle when necessary |
| **Compatibility** | Preserved the original `ClassicPeak` visualizer and configuration name |
| **Testing** | Added mirrored-layout, original-layout, keybinding, responsive-layout, and hidden-mutation regression coverage |

Select the new visualizer with `Ctrl+V`, or set it in `~/.config/cliamp/config.toml`:

```toml
visualizer = "ClassicPeakMirror"
```

The frequency layout runs outward from the center:

```text
High ← Mid ← Bass → Mid → High
```

### Minimal full-screen view

The visualizer controls now have three distinct shortcuts:

| Key | Action |
|---|---|
| `Ctrl+V` | Open the visualizer picker |
| `Shift+V` | Open the original full-screen visualizer |
| `Alt+V` | Open the LGL minimal full-screen visualizer |

The minimal view removes the control legend and vertical frame padding. It
shows only track details, elapsed/duration and playback status, the active
visualizer, and the seek line. Existing playback, seeking, volume, track, and
visualizer controls continue to work while the view is active.

cliamp no longer enforces a minimum terminal size. All views remain active as
the window shrinks, with content clipped only when it cannot physically fit in
the available terminal cells.

See the [fork changelog](CHANGELOG.md) for completed work and the [original implementation plan](visualizer-plan.md) for design history.

---

## Upstream Documentation

The complete original documentation is available in the [upstream cliamp README](https://github.com/bjarneo/cliamp/blob/main/README.md). Additional documentation is available in this repository's [`docs/`](docs/) directory, while upstream releases and project information are available from [bjarneo/cliamp](https://github.com/bjarneo/cliamp).

---

## License

MIT — see [LICENSE](../LICENSE). The original cliamp copyright and license notice are retained.

---

<div align="center">
Built on <a href="https://github.com/bjarneo/cliamp">cliamp</a> · customized by <a href="https://www.youtube.com/@linuxgamerlife">LinuxGamerLife</a>
</div>
