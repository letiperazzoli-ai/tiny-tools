# Tiny Tools

![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)
![License: MIT](https://img.shields.io/badge/license-MIT-green)
![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)

A small collection of handy, dependency-free Python command-line tools for everyday file tasks.

## Features

- **Zero dependencies** — every tool uses only the Python standard library.
- **Single-file scripts** — copy one file and run it anywhere Python 3.10+ is available.
- **Safe by default** — tools only touch the files you point them at and print what they do.
- **Easy to read** — short, documented code you can adapt to your own workflow.

## Tools

| Tool | Purpose | Example |
| --- | --- | --- |
| `rename_lowercase.py` | Rename every file in a folder to lowercase | `python rename_lowercase.py ./photos` |
| `tools/duplicate_finder.py` | Find duplicate files by content hash | `python tools/duplicate_finder.py ./downloads` |
| `tools/text_stats.py` | Count lines, words, and characters in a text file | `python tools/text_stats.py notes.txt` |

## Installation

Clone the repository and run any tool directly — there is nothing to install:

```bash
git clone https://github.com/letiperazzoli-ai/tiny-tools.git
cd tiny-tools
```

Requires Python 3.10 or newer.

## Usage

Rename all files in a folder to lowercase:

```bash
python rename_lowercase.py ./photos
```

Find duplicate files in a directory:

```bash
python tools/duplicate_finder.py ./downloads
```

Show statistics for a text file:

```bash
python tools/text_stats.py notes.txt
```

Run any tool with `--help` (where supported) or without arguments to see its usage.

## Contributing

Contributions are welcome! Please open an issue to discuss larger changes first, then send a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
