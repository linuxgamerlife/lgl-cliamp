# Minimal Fullscreen View and Mirrored Classic Peak

## Summary

Implement as two separate commits:

1. Simplify the Shift+V view to show song details, visualizer, and seek line.
2. Make Classic Peak symmetrical, with bass in the center and high frequencies at both edges.

## Implementation Changes

### Fullscreen view

- Change `renderFullVisualizer` in `ui/model/view.go` to retain:
  - Track title, artist, and album.
  - Elapsed time, duration, and playback status.
  - Existing blank separation before the visualizer.
  - Visualizer.
  - Seek/progress line.
- Remove the blank row and keyboard-help legend below the seek line.
- Keep all existing fullscreen controls operational, including play/pause, track navigation, seeking, volume, visualizer cycling, keymap, exit, and quit.
- Adjust `ui/model/layout.go` from six reserved fullscreen rows to four, giving the two reclaimed rows to the visualizer.
- Preserve terminal-size handling and the existing framed presentation.

### Classic Peak mirroring

- Change only the Classic Peak band mapping in `ui/vis_classic_peak.go`; other visualizers remain unchanged.
- Preserve the current number of rendered columns, spacing, animation, peak caps, and FFT settings.
- Convert the low-to-high spectrum into a symmetric arrangement:
  - Left edge: highest frequency.
  - Center: lowest/bass frequency.
  - Right edge: highest frequency.
  - Odd column counts use one center bass column.
  - Even column counts use two matching center bass columns.
- Build the mirrored levels before animation state is synchronized so bars and falling peak caps use identical column indices.
- Keep `ClassicPeak` unchanged and add the mirrored layout as a separate `ClassicPeakMirror` mode.

## Tests

- Verify fullscreen output contains track details, time/status, visualizer, and seek line but no control legend.
- Verify fullscreen visualizer height increases by exactly two rows at representative terminal sizes and the complete view still fits its width and height.
- Verify fullscreen keyboard controls continue to work despite the hidden legend.
- Add deterministic Classic Peak band-order tests for odd and even column counts:
  - Mirrored positions have equal values.
  - Center position or positions contain the lowest-frequency value.
  - Outer positions contain the highest-frequency value.
  - Output column count and rendered width remain unchanged.
- Retain existing Classic Peak animation, right-edge detail, cap, pause, and rendering tests.
- Run `gofmt` on changed Go files, targeted `ui` and `ui/model` tests, then `go test ./...`.

## Documentation and Assumptions

- Update `docs/keybindings.md` so Shift+V is described as a minimal fullscreen now-playing visualizer with a seek line.
- No website update is needed because the site does not document this view or Classic Peak layout.
- Classic Peak mirroring applies in both normal and fullscreen views.
- The seek line remains interactive through the existing left/right seek keys.
- No public Go API, configuration schema, IPC format, or saved preference changes.
