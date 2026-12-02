# Architecture

The published tree is a static document site:

- index.html contains the history, method, test-record summary and one synthetic schematic.
- styles/site.css contains responsive presentation rules.
- scripts/site.js opens the fixed local schematic in a native dialog; it accepts no external URL or user-supplied path.
- assets contains the F.06 favicon and one rights-reviewed schematic image.
- docs and bilingual README files describe provenance, limits and local validation.

There is no circuit-generation runtime, server-side backend, JavaScript package, telemetry, external API or hardware interface. The test-only Playwright dependency is isolated in requirements-test.txt and is never loaded by the site.
