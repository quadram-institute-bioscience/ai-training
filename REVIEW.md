# GenAI Training — Content Review

Evaluation of the live course (`docs/modules/`, active modules per `docs/_data/course.yml`: `about`, `intro`, `using-llms`, `local-ai`, `literature`, `coding`, `python-api`). Written 2026-09-15. Companion to `CONTENT.md` (full content inventory) — read that first for what each page actually covers.

## Strengths

The course is honest and well-curated rather than generic AI-hype material:

- Real, verifiable failure cases are used instead of abstract warnings (the retracted "mouse penis" AI-image paper, the 2025 *Scientific Reports* autism-image case, the ChatGPT bridge-riddle hallucination).
- The `literature` module's green/yellow/red traffic-light framework for scientific writing is concrete and directly actionable, with worked before/after prompt examples grounded in a real bioinformatics methods section.
- Worked examples throughout (DNA reverse-complement generator, image-gallery Python script, image-generation style prompts) show actual prompts and actual outputs rather than just describing capabilities.

## Gaps, by priority

### 1. Privacy/security content doesn't match the stated learning outcomes
`about/the-course.md` promises learners will be able to "make informed decisions about data privacy" (outcome 2) and "select appropriate deployment models (local vs. cloud) based on data sensitivity" (outcome 3). The only privacy content that exists is a few bullets in `local-ai/what-is-local-ai.md`. Missing:
- Institutional/QIB data-handling policy for AI tools.
- How to actually configure ChatGPT/Claude Team/Enterprise settings to opt out of training-data retention.
- A sensitivity-classification framework ("can I paste this into a cloud LLM?").
- GDPR implications for research data specifically.

This is the single biggest mismatch between the course's stated promises and its actual content.

### 2. No hands-on assessment
The `:notebook:` "exercise" icon is defined in the course legend (`about/the-course.md`) but is **never used anywhere in the active modules** — confirmed by grep, it appears only in the legend itself. Meanwhile a large `exercises/` folder exists on disk with ~10-exercise-per-topic material (prompting, brainstorming, code assistants, coding agents, HTML, Python, Whisper) but isn't linked from `course.yml` or referenced from any active page. Learners get lectures and worked examples but no structured practice, and the trainer has no way to check whether the 5 stated learning outcomes were actually met.

### 3. Agent security is demonstrated but never warned about
`coding/agent-ide.md` and `coding/agent-cli.md` show agents (Claude Code, Crush, Cursor, Antigravity) running shell commands and editing files autonomously, with screenshots of an agent executing commands with permission prompts. There is no discussion of:
- Prompt injection risk when an agent reads untrusted content (web pages, issue text, file contents).
- Data exfiltration via tool calls.
- Running/trusting agent-generated code and its dependencies.

Given the audience is actively being encouraged to try these tools, this is a meaningful omission, not just a nice-to-have.

### 4. Little domain-specific content for a bioinformatics audience
The course is run by QIB's Core Bioinformatics team, but beyond the Ruminococcus literature-search case study (`literature/2025-11-30-example.md`) and two toy JS applets (ORF finder, reverse complement), there is no coverage of:
- AlphaFold / protein structure prediction (not mentioned anywhere).
- LLMs for writing/reviewing bioinformatics pipeline code (Nextflow, Snakemake, etc.).
- Handling genomic or patient-derived data specifically with cloud LLMs (as opposed to generic "sensitive data" advice).

### 5. No glossary
Terms used throughout — transformer, context window, token, RAG, fine-tuning, embedding — are never defined in one place. The original Course-in-a-Box template this site is built on includes a glossary-style module pattern (see `docs/modules/README.md`'s example layout, `references/glossary`) that was never carried over here.

### 6. Copyright/IP and environmental cost are absent
Neither topic appears anywhere in the course, despite both being fairly standard in institutional AI-ethics training now: whose copyright covers AI output, use of copyrighted material in training data, and the compute/energy cost of running large models.

### 7. Content currency risk
`using-llms/overview.md` reads as already partly stale — it pairs "Claude 3.7 Sonnet" with "Claude 3.5 Opus" in describing Anthropic's lineup, which is not a real model combination, suggesting the table was written from memory/marketing copy rather than verified. No page carries a "last reviewed" date, and this table in particular will age quickly given the pace of model releases.

### 8. No model evaluation methodology
Learners get a vendor-feature comparison table (`using-llms/overview.md`) and a handful of anecdotal one-shot comparisons (the CV and reverse-complement examples across ChatGPT/Claude/Ollama), but no guidance on how to systematically evaluate or benchmark outputs for their own task.

## Suggested next steps

Highest value for effort, in order:

1. Add a data-sensitivity / privacy decision page — directly closes the gap against stated learning outcomes 2 and 3.
2. Add an "agent risks" section to the `coding` module — prompt injection, exfiltration, trusting generated code.
3. Wire up (or trim) the `exercises/` folder — either link relevant exercises into the active modules with the existing `:notebook:` icon, or remove it if it's not meant to be used, to avoid confusing future maintainers.
4. Add a short glossary page, linked from `about`.
5. Spot-check and date-stamp the model/vendor comparison tables (`using-llms/overview.md` especially).
