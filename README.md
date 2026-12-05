# Scientific Research AI Toolkit

A personal collection of reusable prompts and agent skills for scientific research, academic writing, and publication figures. The toolkit is intentionally Markdown-first: the instructions require no additional framework or plugin. Executing a plotting task uses the research project's plotting environment.

## Contents

| Type | Name | Purpose |
|---|---|---|
| Skill | [`scientific-writing`](skills/scientific-writing/SKILL.md) | Natural scientific prose, scientific rigor, and LaTeX editing |
| Skill | [`scientific-plotting`](skills/scientific-plotting/SKILL.md) | Paper figures with personal styling, precise labels and legends, scientific checks, and verified exports |
| Prompt | [`scientific-writing.md`](prompts/scientific-writing.md) | Standalone writing instructions for any AI tool |
| Prompt | [`scientific-plotting.md`](prompts/scientific-plotting.md) | Standalone plotting instructions and a task-details form |

## Quick start for Claude Code (macOS / Linux)

### 1. Install the skill

Open a terminal in this repository's root directory and run:

```bash
bash install.sh scientific-writing
```

The installer creates a symbolic link to the skill at `~/.claude/skills/scientific-writing`. If `CLAUDE_CONFIG_DIR` is set, it uses that configuration directory instead. It does not overwrite existing files, directories, or unrelated links. Keep the repository in a stable location so the symbolic link remains valid.

Alternatively, from the repository root, install the skill manually:

```bash
mkdir -p "$HOME/.claude/skills"
ln -s "$PWD/skills/scientific-writing" "$HOME/.claude/skills/scientific-writing"
```

If the destination already exists, inspect it before making changes. Do not force an overwrite. Adjust the destination if you use a nondefault Claude configuration directory.

### 2. Open a manuscript project

```bash
cd /path/to/your/manuscript
claude
```

Replace the example path with your actual manuscript directory. In the Claude Code session, type `/scientific-writing`. Check the slash-command menu if the skill is not visible. Verify the symbolic link and `SKILL.md`, then start a new Claude Code session if necessary.

### 3. Use the skill

Enter these instructions **inside Claude Code**, not in the terminal shell. Replace the example filenames with your actual files.

```text
/scientific-writing Polish introduction.tex with minimal changes.
/scientific-writing Rewrite the Methods section for clarity and scientific logic.
/scientific-writing Draft the Results section using the available figures and experimental results.
/scientific-writing Review main.tex for unnatural prose. Show suggestions only. Do not edit files.
/scientific-writing Audit the equations, claims, and experiments in the full manuscript.
```

The skill distinguishes local polishing, substantive rewriting, drafting, and scientific review. It reads the full manuscript checklist only when the task warrants it.

By default, you can invoke the skill manually, and Claude may also select it automatically for relevant writing tasks. For manual invocation only, add `disable-model-invocation: true` to the YAML frontmatter in `skills/scientific-writing/SKILL.md`, between the two `---` lines. This is a Claude Code-specific setting. Start a new session to test the change.

### 4. Add personal writing references

Place your preferred `.tex`, `.md`, or `.pdf` writing samples in:

```text
skills/scientific-writing/references/personal/
```

Choose one to three representative papers or excerpts, along with a `writing-preferences.md` file containing your own approved revisions. This directory is excluded from Git except for its README, helping prevent accidental publication of private manuscripts. See the [reference instructions](skills/scientific-writing/references/personal/README.md).

The existing [author style guide](skills/scientific-writing/references/author-style.md) provides provisional style notes and links to public papers, rather than a complete writing corpus. Claude can consult relevant local samples as needed without loading every paper for every edit.

### 5. Update or uninstall

After connecting the repository to GitHub, pull updates from its root directory:

```bash
git pull
```

Because the installation uses a symbolic link, the installed skill points to the updated files. Start a new Claude Code session to ensure that the updated instructions are loaded. Local ignored writing samples are not synchronized through Git.

To uninstall the skill, inspect the link first:

```bash
ls -ld "$HOME/.claude/skills/scientific-writing"
```

Once you confirm that it is a symbolic link to this repository, remove it:

```bash
unlink "$HOME/.claude/skills/scientific-writing"
```

This removes the link, not the source files. Adjust the path if you use a nondefault configuration directory.

## Repository structure

```text
scientific-research-ai-toolkit/
├── README.md
├── install.sh
├── .gitignore
├── prompts/
│   ├── README.md
│   ├── scientific-writing.md
│   └── scientific-plotting.md
└── skills/
    ├── scientific-writing/
    │   ├── SKILL.md
    │   ├── agents/openai.yaml
    │   └── references/
    │       ├── author-style.md
    │       ├── examples.md
    │       ├── manuscript-checklist.md
    │       └── personal/README.md
    └── scientific-plotting/
        ├── SKILL.md
        ├── agents/openai.yaml
        ├── examples/
        │   ├── README.md
        │   ├── generate_figures.py
        │   └── figures/
        └── references/
            ├── visual-style.md
            └── figure-checklist.md
```

## Scientific plotting

Install the plotting skill independently using the existing installer:

```bash
bash install.sh scientific-plotting
```

Inside Claude Code, supply the current task's authorized files and relevant scientific context:

```text
/scientific-plotting Create a two-column reference/prediction/error figure from the supplied arrays. Use the manuscript's units and metric definitions, and save the figure and plotting source in figures/.
/scientific-plotting Refine the labels, legend, and spacing of the existing profile figure for an 89 mm width. Preserve the data and statistics.
/scientific-plotting Audit this figure's units, uncertainty bands, color scales, and final-size readability. Report issues without editing files.
```

For an AI interface without skill support, use the [standalone plotting prompt](prompts/scientific-plotting.md). The [visual guide](skills/scientific-plotting/references/visual-style.md) describes personal style and provisional dimensions; the [checklist](skills/scientific-plotting/references/figure-checklist.md) covers scientific meaning, labels, uncertainty, and export verification.

The [synthetic plotting examples](skills/scientific-plotting/examples/README.md) include a runnable Python script, captions, and PDF and PNG exports for three paper figure layouts.

The plotting guidance abstracts visual conventions from four private reference notebooks. Their code, data, results, and embedded figures are not bundled, and using the skill does not require them. New plots should use fresh plotting code and the current task's authorized data. Keep confidential research inputs outside this reusable toolkit.

## Add more prompts or skills

Store standalone prompts in `prompts/`. Store reusable agent skills in `skills/<name>/SKILL.md`. Install each skill independently. Add scripts, references, or templates only when the task requires them.

For example, create a literature review skill directory:

```bash
mkdir -p skills/literature-review
```

Create `skills/literature-review/SKILL.md` with the following structure:

```markdown
---
name: literature-review
description: Review and compare scientific papers on a specified research question.
---

# Literature Review

[Add your preferred instructions here.]
```

After completing the instructions, run `bash install.sh literature-review` and invoke `/literature-review` in Claude Code. This is an example of how to extend the toolkit, not an implemented skill included in this release. The optional `agents/openai.yaml` metadata is intended for interoperability and is not required by Claude Code.

## Publish to GitHub

Extract the ZIP archive, open a terminal in the repository root, and initialize Git:

```bash
git init
git add .
git status
git commit -m "Initialize scientific research AI toolkit"
git branch -M main
```

Review `git status` before committing to ensure that no private manuscripts, credentials, or internal group files are staged. A private repository is recommended initially.

If GitHub CLI is installed and authenticated, create and push the repository:

```bash
gh repo create scientific-research-ai-toolkit --private --source=. --remote=origin --push
```

Alternatively, create an empty repository on GitHub and follow its instructions for adding a remote and pushing an existing repository. This toolkit does not create a remote repository automatically.

## Design and sources

The writing skill is an original synthesis rather than a copy or fork of another skill. It is deliberately independent of the lab's manuscript shell and multi-reviewer workflow.

- [Scientific Writing Skills](https://github.com/dvdsosa/scientific-writing-skills), especially `sciwrite-prose`, a third-party project inspired by Kristin Sainani's Stanford *Writing in the Sciences* course. This repository adapts general prose principles from its public documentation rather than bundling its source or scripts. It is not a Stanford-official skill.
- The author's public research papers listed in [author-style.md](skills/scientific-writing/references/author-style.md), used to identify broad explanatory preferences. No article text or full PDFs are redistributed here.
- Core scientific quality requirements from the author's supplied group writing guidelines, restated independently. No private original files, templates, or review-system scripts are included.
- [Claude Code Skills documentation](https://code.claude.com/docs/en/skills) and [Memory / CLAUDE.md documentation](https://code.claude.com/docs/en/memory).

All documentation and skill instructions are in English. Personal samples remain local unless you choose to publish them. No third-party executable skill is bundled or run. Review licensing and permissions before adding third-party material. No repository-wide open-source license has been selected yet. Choose one after deciding what you are permitted to share.

## Testing

The skill structures and local symbolic-link installer have been checked. Scientific writing quality still requires testing on real manuscript passages with Claude Code. The plotting instructions were reviewed against the private reference figures. The synthetic example script was run and its exported figures were inspected. Apply the scientific and visual checks to each new research figure.
