# Validation

The page is static HTML, CSS, JavaScript and one local PNG. It requires a static HTTP server and makes no external runtime requests.

Run the Python unittest suite, then node --check scripts/site.js. For browser validation install the pinned test dependency, install Chromium with Playwright, serve the repository at an HTTP root, and run tests.test_browser. It checks Chromium under /circuitforge/. Playwright is test-only and not loaded by the page.
