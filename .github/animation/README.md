# Workflow preview

Install Pillow and run these commands from the repository root.

```sh
python3 .github/animation/render_preview.py --scenes .github/animation/scenes --id skill-comparison --out assets/features
python3 .github/animation/render_preview.py --scenes .github/animation/scenes --id skill-comparison --social assets/social-preview.png
```

The base result comes from the actual [market sizing](../../examples/market-sizing.md) and [SOM sensitivity](../../examples/som-sensitivity.md) reports. The illustrated Oria slide plots all three annualized values on one scale. The modeled SOM uses 180 sites at USD 4,800 per site annually at the end of 2029. The README builder records hashes for the scene, renderer, GIF, and social preview in `preview-receipt.json`.

See the [asset notes](../../assets/README.md) for image provenance.
