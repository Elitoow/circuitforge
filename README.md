# CircuitForge — Technical Showcase

CircuitForge is an experimental electronics research showcase about code-driven circuit descriptions and generated previews. This public release is a static gallery, not the complete historical application.

## Online demo

https://elitoow.github.io/circuitforge/

## Scope

- Summarizes recovered A0.1–A0.4 and the B.06/C.06 schematic-layout comparison.
- Includes one new generic LED schematic render.
- Excludes historical circuit source, pin maps, generator toolchain, dependency tree, historical renders, PCB images and fabrication outputs.
- Includes no backend and makes no external runtime requests.

The image uses symbols from schematic-symbols 0.0.251 under its MIT notice. See THIRD_PARTY_NOTICES.md.

## Run locally

Serve the repository root with a static HTTP server, for example Python http.server on port 8000, then open localhost:8000. Under a project subpath the page is tested at /circuitforge/. No Python backend is needed.

## Limitations

This is not a full EDA editor, electrical simulator, ECU or validated design. No electrical, thermal, EMC, independent ERC, fabrication or hardware validation was performed. Historical A0.4 autorouting did not complete; J2_SD orientation remains inferred. Do not manufacture, power or install any circuit shown here.

## Provenance and AI assistance

The owner reports Codex generated most project code under their direction. The archive does not establish line-by-line authorship. OpenAI Terms say the user owns Output as between user and OpenAI, subject to applicable law; they do not clear third-party material or guarantee uniqueness. See docs/PROVENANCE.md.

## License

MIT applies only to original code and documentation authorized by the owner. Third-party notices remain applicable; MIT does not extend to excluded historical materials.
