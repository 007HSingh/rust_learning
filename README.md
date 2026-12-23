# Rust Book and Rustlings

My journey through [The Rust Programming Language](https://doc.rust-lang.org/book/)
and the [Rustlings](https://github.com/rust-lang/rustlings) exercises, with a
reproducible Nix flake dev environment.

## Layout

| Path                                             | Contents                                                           |
| ------------------------------------------------ | ------------------------------------------------------------------ |
| `hello_world/`, `hello_cargo/`, `guessing_game/` | Projects from the book, by chapter                                 |
| `rustlings/`                                     | Rustlings exercises and my solutions                               |
| `flake.nix`, `flake.lock`                        | Dev shell: cargo, rustc, clippy, rustfmt, rust-analyzer, rustlings |
| `.envrc`                                         | direnv hook (`use flake`)                                          |

## Setup

Requires [Nix](https://nixos.org/download) with flakes enabled. direnv is optional.

```sh
git clone https://github.com/007HSingh/rust_learning.git
cd rust_learning
nix develop        # or: direnv allow
```

Then, inside the shell:

```sh
cd rustlings
rustlings          # start or resume the exercises
```

## Progress

- [x] Ch 1: Getting Started
- [x] Ch 2: Programming a Guessing Game
- [x] Ch 3: Common Programming Concepts
- [x] Rustlings: intro, variables

## Commit style

This repo follows [Conventional Commits](https://www.conventionalcommits.org/),
for example `feat(rustlings): solve variables1-6`.

## License

[MIT](LICENSE)
