# AppDesign-Skill

[Brazilian Portuguese (pt-BR)](README.pt-BR.md) · [English](README.md)

A reusable skill for app design, UX, and software architecture. It helps you turn research into a distinct visual language and carry it through user flows, components, and experiences outside the app.

## One-command installation

Download and extract the ZIP from GitHub or clone the repository. Open a terminal in the downloaded repository root, where `app-design-architecture/` is located, and run **only the command for your chosen destination**. Use project-local destinations if this directory is also the project where the agent will work. Otherwise, replace `./app-design-architecture` with the quoted absolute path to the downloaded skill folder and run the command from your target project's root.

### macOS, Linux, or Git Bash

```bash
# Codex — this project only
mkdir -p .agents/skills && cp -R ./app-design-architecture .agents/skills/

# Claude Code — this project only
mkdir -p .claude/skills && cp -R ./app-design-architecture .claude/skills/

# Claude Code — all projects for your user account
mkdir -p ~/.claude/skills && cp -R ./app-design-architecture ~/.claude/skills/
```

### Windows PowerShell

```powershell
# Codex — this project only
New-Item -ItemType Directory -Force .agents/skills -ErrorAction Stop | Out-Null; Copy-Item -LiteralPath ./app-design-architecture -Destination .agents/skills -Recurse -Force

# Claude Code — this project only
New-Item -ItemType Directory -Force .claude/skills -ErrorAction Stop | Out-Null; Copy-Item -LiteralPath ./app-design-architecture -Destination .claude/skills -Recurse -Force

# Claude Code — all projects for your user account
New-Item -ItemType Directory -Force "$HOME/.claude/skills" -ErrorAction Stop | Out-Null; Copy-Item -LiteralPath ./app-design-architecture -Destination "$HOME/.claude/skills" -Recurse -Force
```

Copy the entire folder, not just `SKILL.md`. The entry point should be at `<destination>/app-design-architecture/SKILL.md`. If the skill is already installed, these commands may overwrite files with the same names. For other agents, check their documentation for supported skill directories.

## Usage

Open your agent from the target project root and ask it to use `app-design-architecture`. Describe your goal, audience, and platform. For example:

> Use the `app-design-architecture` skill to design the main flow of a mobile personal finance app for beginners. Propose a visual language, screen states, and an initial architecture.

This README and the skill are written in English (`metadata.language: en`). The [Portuguese README](README.pt-BR.md) is in Brazilian Portuguese (pt-BR).

## Repository layout

```text
app-design-architecture/
  SKILL.md                     # main instructions
  references/                  # research, UX, architecture, validation, and sources
  assets/                      # DESIGN and architecture templates
  examples/                    # hypothetical example
  evaluations/                 # evaluation scenarios
  scripts/validate_skill.py    # local structure check
```

Run `python app-design-architecture/scripts/validate_skill.py` from the repository root to check the skill's structure and local references. The script does not assess visual quality or full accessibility conformance.

**Version 1.3.0:** adds guidance on [mobile prototypes and evaluation](app-design-architecture/references/mobile-prototypes-and-evaluation.md): visual references, platform interactions, a real-versus-simulated feature matrix, product pages, and evidence-based comparative evaluation. Retains [perceived quality](app-design-architecture/references/perceived-quality.md), research, `DESIGN.md`, architecture, and accessibility guidance.

## License

Distributed under the [MIT License](LICENSE).
