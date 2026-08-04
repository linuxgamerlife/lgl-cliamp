# LGL Cliamp Changelog

This changelog records changes made specifically for the `linuxgamerlife/lgl-cliamp` fork. Changes inherited from the upstream `bjarneo/cliamp` project are not duplicated here.

Fork baseline: upstream commit `164f5f8`.

## Unreleased

### Added

- Added `ClassicPeakMirror`, a separate Classic Peak visualizer with bass frequencies in the center and high frequencies at both outer edges.
- Added an `Alt+V` minimal full-screen view containing only track details, playback time/status, the visualizer, and seek bar.
- Added odd-width, even-width, single-column, mode-selection, original-layout, keybinding, responsive-layout, and hidden-mutation regression tests.
- Added Fedora COPR packaging for `lgl-cliamp-1.62.0-1`, including a separately named binary, desktop entry, and icon so it can be installed alongside upstream cliamp.

### Changed

- The minimal full-screen view uses the complete terminal height and keeps existing playback, seeking, volume, track, and visualizer controls active without displaying a control legend.
- Undersized views now remain interactive and clip content to the available terminal rectangle.

### Removed

- Removed top and bottom frame padding from the `Alt+V` minimal full-screen view.
- Removed the global `40x10` minimum terminal-size restriction and resize-warning screen.

### Documentation

- Added `ClassicPeakMirror` to the example configuration and visualizer option reference.
- Added `Alt+V` to the keybinding reference and documented unrestricted terminal resizing.
- Added the fork-specific visualizer implementation plan under `lgl/`.
- Added an AI Disclaimer badge and disclosure noting the heavy use of LLM coding assistance for fork-specific modifications.
- Added Fedora COPR installation, coexistence, and source-build instructions.

### Compatibility

- Kept the original `ClassicPeak` visualizer and its configuration name unchanged.
