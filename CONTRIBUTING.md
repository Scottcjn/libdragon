# Contributing to libdragon

Thanks for helping improve libdragon. This repository is an SDK for Nintendo 64
homebrew, so good contributions are careful about hardware behavior,
toolchain compatibility, and keeping examples easy to verify.

## Getting Started

1. Read `README.md` and the linked installation wiki before changing build
   logic, public headers, or examples.
2. Install the libdragon N64 toolchain and set `N64_INST` to the toolchain
   installation directory.
3. Use the `trunk` branch for stable changes unless a maintainer asks you to
   target another branch.
4. Keep changes focused. Separate library behavior changes, tool updates,
   examples, and documentation into different pull requests when practical.

## Development Workflow

- Build the SDK and tools with `./build.sh` after setting `N64_INST`.
- Run `./build.sh --test` when your change affects runtime behavior, public
  headers, RSP/RDP code, filesystem behavior, tools, or examples.
- For smaller local loops, use the Makefile targets that match your change:
  `make libdragon`, `make tools`, `make examples`, and `make test`.
- If you touch generated files, run the documented regeneration target such as
  `make regen` and include the generated output in the same pull request.

## Code Style

- Follow the surrounding C, C++, assembly, and Makefile style in the file you
  are editing.
- Keep public APIs documented and stable. Changes to installed headers in
  `include/` should be deliberate and called out in the pull request.
- Avoid unnecessary formatting churn in low-level files, especially assembly,
  linker scripts, and hardware register code.
- Prefer clear names and comments for hardware-specific behavior that is not
  obvious from the code.

## Examples and Tests

- Update or add examples when a feature needs a runnable demonstration.
- Keep examples small enough to show the specific SDK feature being exercised.
- Add or update tests under `tests/` when changing library behavior that can be
  covered by the test ROM.
- Mention whether you verified with an emulator, development cartridge, or only
  by building locally.

## Pull Request Checklist

Before opening a pull request, include:

- A short summary of the change and why it is needed.
- The validation commands you ran, such as `./build.sh`, `./build.sh --test`,
  `make libdragon`, `make tools`, `make examples`, or `make test`.
- Any relevant emulator, cartridge, operating system, or toolchain details.
- Notes about compatibility risk if the change touches public headers, linker
  scripts, boot code, RSP/RDP paths, filesystems, or save data.

Documentation-only changes can use lighter validation, but should still pass
basic Markdown review and avoid stale links or instructions.
