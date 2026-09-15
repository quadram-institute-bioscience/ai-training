# GenAI Training — Structure Review

Structural analysis of the course at the module → page level: missing modules, missing pages within existing modules, and other organizational recommendations. Written 2026-09-15. Companion to `CONTENT.md` (full inventory) and `REVIEW.md` (content-gap evaluation) — read those first for what each page currently covers.

Current active modules, in `course.yml` nav order: `about`, `intro`, `using-llms`, `local-ai`, `literature`, `coding`, `python-api`.

## 1) Missing modules

| Proposed module | Why it deserves a top-level module, not just a page |
|---|---|
| **`privacy-and-data`** | The course promises "informed decisions about data privacy" and "local vs. cloud based on sensitivity" as explicit learning outcomes (`about/the-course.md`), but the only privacy content is a few bullets buried in `local-ai/what-is-local-ai.md`. This is the clearest missing-module case — it's promised in the syllabus but has no home. |
| **`practice`** (or reactivate `exercises`) | There's already a full unlinked `exercises/` folder and a `:notebook:` icon defined but unused anywhere in the live nav. Rather than a page bolted onto each module, a dedicated practice module (curated, trimmed down from the current generic bank) gives the course a visible "do it yourself" section and a place to point the `:notebook:` icon at. |
| **`reference`** | Glossary + `about/reading-materials.md` + a model/tool comparison cheat-sheet belong together as a lookup resource, separate from linear lecture content. Right now "reading materials" is stranded inside `about`, and there's no glossary at all despite heavy use of terms like transformer, context window, RAG, fine-tuning. |

Recommend stopping at three. A "wrap-up / next steps" module is tempting (the site currently just stops after `python-api/extras.md` with no closing page), but that's better as a single page than a whole module — see §3.

## 2) Missing pages inside existing modules

| Module | Suggested new page | Rationale |
|---|---|---|
| `intro` | **How LLMs are trained** (pretraining → fine-tuning → RLHF, tokens, context window) | The module jumps from n-grams straight to hallucination without ever explaining what a token/context window is — both terms get used casually in `using-llms/prompt-engineering.md` before they're defined anywhere. |
| `using-llms` | **Choosing the right tool for the task** (decision page, not a feature table) | `overview.md` is a feature-comparison table; nothing tells a learner *when* to reach for Perplexity vs. Claude vs. local Ollama. |
| `using-llms` | Dedicated pages for **Gemini** and **Copilot** (or fold Mistral/Llama/DeepSeek into one "other tools" page) | Current depth is uneven — 4 tools (ChatGPT, Claude, Perplexity, Duck.ai) get full worked-example pages, 5 (Gemini, Mistral, Meta LLaMA, Copilot, DeepSeek) get one table row in `overview.md`. Copilot in particular is relevant for an NBI/Office 365-heavy institution. |
| `local-ai` | **RAG hands-on** walkthrough | RAG is name-dropped in `what-is-local-ai.md` and `python-api/more.md` but never actually taught — a real gap given it's one of the most useful local-AI use cases for researchers with their own document corpus. |
| `local-ai` | **Hardware & limitations** reality-check page | The course sells local AI's privacy benefits but never gives a concrete "what can you actually run on a typical laptop" table (RAM/VRAM needed per model size). |
| `literature` | **Traditional search vs. AI tools** page | `overview.md` has a one-line warning that PubMed "scans a different set of papers" but never expands it — worth a real comparison, plus a note on reference-manager integration (Zotero/EndNote). |
| `coding` | **Agent risks** (prompt injection, exfiltration, trusting generated code/dependencies) | The module shows agents running shell commands with no safety discussion at all. |
| `python-api` | **RAG from Python** hands-on | Same gap as local-ai — mentioned as a bullet in `more.md`, never implemented as a worked example, despite the module otherwise being very hands-on (image gallery, image generation). |
| `python-api` | **Data governance when calling APIs** | OpenRouter/OpenAI/Anthropic APIs send data off-premises just like the chat UIs — this module teaches sending data to third-party APIs without ever cross-referencing the privacy concerns raised elsewhere. |

## 3) Other structural suggestions

- **Split `literature` into two modules.** It currently bundles two distinct threads under one nav tab: literature-search tools (`overview`, `elicit`, `scispace`, the Ruminococcus example) and scientific-writing ethics/policy (`scientific-writing`, `green`, `yellow`, `red`). At 8 pages it's the largest module by far, and the two threads don't depend on each other — splitting into `literature-search` and `scientific-writing` would make the side-toolbar nav clearer.
- **Move `content/`, `customize/`, `setup/` out of `modules/`.** These are pure Course-in-a-Box template boilerplate (how to fork the repo, set a custom domain, add Google Analytics) with zero AI content. Sitting inside `modules/` next to real course material, they're a trap for anyone browsing the directory expecting course content — better relocated to something like `docs/_template-docs/` or removed if the template docs aren't needed anymore.
- **Move `extras/` out of `modules/` too.** It's data files (CSVs, a zip, a generated report) backing one page in `literature`, not a module — its current location implies it's browsable/navigable course content when it isn't.
- **Add a single closing page**, e.g. `about/whats-next.md` or a last page in `python-api` — right now the course just stops after `python-api/extras.md` with no summary, no link back to `about/reading-materials.md`, and no feedback/survey pointer. A two-hour classroom course especially benefits from an explicit "you are done, here's what to do next" landing point.
- **Decide the exercises bank's fate explicitly.** Either wire `exercises/` into the modules it supports (linked via `:notebook:` from the relevant page, trimmed to a reasonable size) or delete it — right now it's ~89KB of orphaned content that a future maintainer might assume is either live or safe to ignore, and neither is clearly true.
