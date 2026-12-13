# Diagram sources

Each `img_*.py` writes one diagram in a dark and a light version. `base.py` holds the shared palette (the osintnet.uk
dark and light tokens), renders with headless Chrome, crops and compresses to 256-colour PNG.

Fonts are not included. Put `atkinson.woff2` (Atkinson Hyperlegible Next), `fraunces.woff2` (Fraunces) and
`jbmono.woff2` (JetBrains Mono) in `tools/fonts/`; all three are under the SIL Open Font License. Then run
`python3 img_hero.py` (and the others) from `tools/`. Output goes to `tools/out/`.
