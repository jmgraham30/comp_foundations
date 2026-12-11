# Contributing and maintaining

## Previewing the site locally

Install Quarto, then from the repository root:

```
quarto preview
```

## Rendering and publishing the website

The Python code in the tutorials runs when the site is rendered, using the environment recorded in `pyproject.toml` and `uv.lock`. The R tutorials need R with the `knitr`, `rmarkdown`, and `tidyverse` packages installed (`install.packages(c("knitr", "rmarkdown", "tidyverse"))`). One-time setup, from the repository root:

```
uv sync
```

Then render with:

```
uv run quarto render
```

(Use `uv run quarto preview` while writing.) If you add a Python package that a tutorial needs, use `uv add <package>` and commit both `pyproject.toml` and `uv.lock`.

The site at <https://computational-foundations.netlify.app/> is served from the committed `_site/` folder, so **render before you commit**:

```
uv run quarto render
git add -A
git commit -m "Describe the change"
git push
```

If you forget to render, the website will not show your changes.

## Adding a tutorial

1. Create `tutorials/NN-topic-name.qmd` (zero-padded number, lowercase, hyphens).
2. Include learning goals, worked examples, exercises, and a short "check your understanding" section.
3. Link it from the topic table in `README.md`, and add it to the sidebar in `_quarto.yml` if desired.
4. If a [companion resource](README.md#companion-resources) has a relevant chapter, add a "Further reading" box at the end linking to it (link only to pages that exist).
5. If the tutorial needs packages, record them with `uv add` / `renv::snapshot()` in a project-level environment.

## Reporting problems

Open an issue at <https://github.com/jmgraham30/comp_foundations/issues> with your operating system, the step, and the exact error message.

## Keeping setup guides current

Each setup guide has a "last reviewed" date. When you verify the instructions on a new OS version or tool release, update it.
