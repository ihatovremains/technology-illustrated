# Technology, Illustrated

An independent visual series by Takaaki Suzuki. The GitHub Pages site is in `docs/`. Open `docs/index.html` locally for a preview. The HTML, CSS and images work without a build service or third-party requests.

## Add an issue

1. Create `docs/issues/NN/index.html` with the spread, its readable text, source links and the “About the series” credit from the home page. Place the full image, display preview and index thumbnail in `docs/assets/`.
2. Add the issue number, metadata and relative asset paths to `editorial/issues.json`. For the series link card, set `share_image` to the magazine-style 1200 × 627 JPEG and describe it in `share_alt`.
3. Run `python3 editorial/build.py`. The highest issue number becomes the cover story and all issues appear in the index, newest first. The series link preview currently features issue 02.

The first issue uses the approved sunlit yellow edition of “What travels with a $12 payment?” The full-resolution PNG has SHA-256 `6015b73ec6a2b1106d78e3c0a947573284ff5385759d0644e10b264f9542e206`.

The second issue uses the approved revised “Spiral” spread. The full-resolution PNG has SHA-256 `2dfa9dc5ea35620f1e59800e48c773e565b58478e3b217e7e0539019449ba37a`.

The third issue uses the approved revised Bookshelf spread, “Am I free on Friday?” The full-resolution PNG has SHA-256 `50aa6b9898e67bcaa7321e9cbd43e40128e1db14404bc995b5021026d61640b7`.
