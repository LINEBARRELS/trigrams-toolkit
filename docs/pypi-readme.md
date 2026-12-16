# trigrams-toolkit

Command-line tools, schemas, core types and reference materials for **Trigrams toolkit**.

## Requirements

- Python 3.11 or newer

## Installation

Install or upgrade the CLI package globally with `uv`:

```sh
uv tool install -U trigrams-toolkit
```

Or install with `pip`:

```sh
python -m pip install trigrams-toolkit
```

## Included CLI Commands

| Command | Purpose |
| --- | --- |
| `project-state` | Register and query project Modules, Features, Artifacts and relations in `.project-state/state.json`. |
| `plan-toolkit` | Compile plan snapshots, inspect task dependencies, list runnable tasks and track Plan / Task status. |
| `handbook` | Discover, load, locate and validate workbooks, principles and core judgements. Import approved principles into a project. |
| `harness-install` | Preview and apply project extension snapshots (`.agents/extensions/`), install missing Skills in the project or globally, and archive explicit project paths. |

## Quick Usage

Help (`-h` / `--help`) and version (`-v` / `--version`) can be queried from any directory:

```sh
project-state --version
project-state --help
plan-toolkit --help
handbook --help
harness-install --help
```

The CLI package includes the core materials and their attachments. You can read them without installing Skills or setting up a project.

```sh
handbook list --kind workbook
handbook load core:workbook:project-setup
```

To open an attachment, use `handbook locate core:workbook:project-setup` and resolve links relative to the directory containing `entryPath`.

Run project commands from the target project root. For project-only Skill installation, include `"skillScope": "project"` in each `harness-install install preview` input. Omitting the field keeps the global default. Apply the reviewed preview unchanged.

## Links

- Source & Skills: https://github.com/LINEBARRELS/trigrams-toolkit
- Issues: https://github.com/LINEBARRELS/trigrams-toolkit/issues

## License

MIT. See the bundled `LICENSE` and `THIRD_PARTY_NOTICES.md` files for details.
