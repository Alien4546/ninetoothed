# MiniMax-H3 adopted finals attention sources

These are the actual retained NineToothed DSL and LLVM sources for the selected
BF16 gfx936 kernels. H3 D128 uses M128/N16/W4/S1; video-VAE D64 uses
M128/N32/W4/S1. Other experimental tile, affine-normalization, SwiGLU and index
candidates are not included as selected implementations.

`selected_kernels.json` records source checksums, precision/ABI settings and the
SHA256 of each selected runtime library. `compatible.llir` records the adopted
lowering and toolchain-compatible LLVM source; the DSL file alone is not a claim
that every local compiler version reproduces the exact binary. No compiler or
GPU runtime binary is vendored here.

The existing AOT/compiler changes remain in `src/ninetoothed/`. The configurable
`NINETOOTHED_CACHE_DIR` improvement is retained; it differs from the original
working-site generation.py only in cache-directory selection.

Run the CPU source check:

```bash
python examples/songshan_h3/verify_sources.py
```

For the complete prebuilt inference environment and official 768x928, 50-step,
124-frame, seed42 generation entry use the public project:
https://github.com/Alien4546/songshan-h3-final
at commit `101a7f4261076df09daf5d21de193aa056f52bd9`.
The runtime's end-to-end validation status is recorded there; this source check
does not claim a new full rebuild or GPU validation.
