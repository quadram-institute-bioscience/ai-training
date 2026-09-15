# Course Content Reference

Detailed inventory of everything under `docs/modules/`, for an agent that needs to know what course material already exists before editing, extending, or reorganizing it. Generated 2026-09-15.

Two groups of folders live here:

- **Active course modules** — listed in `docs/_data/course.yml` (`modules:` key), in this exact order: `about`, `intro`, `using-llms`, `local-ai`, `literature`, `coding`, `python-api`. These render as top-nav tabs on the live site.
- **Inactive / non-course folders** — `content`, `customize`, `setup`, `exercises`, `extras`. Present on disk but **not** in `course.yml`, so they don't appear in site navigation. `content`/`customize`/`setup` are leftover Course-in-a-Box template documentation (not about LLMs at all); `exercises` is a large unlinked AI-generated exercise bank; `extras` holds supporting data files, not renderable as a module page.

Section ordering within a module is controlled by the date prefix on each `_posts/*.md` filename, not the real calendar date (Course-in-a-Box convention — see `docs/modules/README.md`).

---

## Active course modules (in nav order)

### 1. `about/` — course framing
| File | Title | Content |
|---|---|---|
| `2000-01-01-the-course.md` | The Course | Course blurb (LLM fundamentals, hallucination risk, local/private use); legend for the site's icons (:arrow_right: further reading, :bulb: key point, :notebook: exercise, :construction: WIP); full course-info table (audience: everyone at NBI, 2h classroom session, 6–18 attendees) and 5 learning outcomes (evaluate hallucinations/bias, privacy/integrity decisions, local vs cloud choice, prompting Claude/ChatGPT/Perplexity, using Elicit-style literature tools). Prerequisites: none beyond basic computer literacy. |
| `2000-01-02-the-trainer.md` | The Trainer | Bio of Andrea Telatin, Head of Bioinformatics at Quadram Institute Bioscience; background in NGS bioinformatics; includes a ChatGPT-generated cartoon portrait. |
| `2000-01-03-reading-materials.md` | Reading Materials | Curated entry-level reading list: books (StatQuest ML guide, *How Not to Be Wrong*), video playlists (StatQuest, 3Blue1Brown neural nets/linear algebra/calculus, Khan Academy stats), and prompt-engineering resources (Coursera, UK Gov guide, Anthropic's prompt engineering docs). |

### 2. `intro/` — ML/LLM fundamentals
| File | Title | Content |
|---|---|---|
| `2000-01-01-what-is-machine-learning.md` | What is Machine Learning? | Embedded intro-lecture video. Explains linear regression with a worked car-weight/mpg example (`y = b + ax`); introduces neural networks as stacked simple functions, using the Iris flower dataset (train/test split, overfitting) and digit recognition (pixels → vector input) as running examples; links to a Colab notebook and the 3Blue1Brown neural-network tutorial. |
| `2000-01-02-what-are-llms.md` | What are Large Language Models? | Frames LLMs via the phone-keyboard n-gram analogy, then defines LLMs as next-word predictors turned into chatbots via a system prompt. Embeds two videos: a general LLM explainer and an Anthropic interpretability-research summary ("circuits" in model "thoughts"). |
| `2000-01-03-limitations-of-llms.md` | Limitations of LLMs | Walks through the classic "bridge-crossing riddle" trap (GPT-3.5 gives a memorized-but-wrong answer) to illustrate training-data pattern-matching over true reasoning; discusses the Google AI Overview hallucination example from search. Ends with a :construction: WIP marker — treat as a page still being expanded. |
| `2000-01-04-ethics.md` | Ethics | Core "responsible use" module: accountability (1979 IBM slide: "a computer must never take decisions"), disclosure norms; real bad-practice examples (an Elsevier paper with visible LLM boilerplate text, the retracted "mouse penis" AI-image paper, a 2025 *Scientific Reports* AI-generated autism image likely to be retracted). Defines "Three Foundation Pillars": (1) know your data/biases, (2) maintain scientific rigor (verify, document, "slow science"), (3) practice transparency. Links to Bergstrom & West's "Calling Bullshit"-style site (thebullshitmachines.com). |
| `2000-01-05-enshittification.md` | "AI Slop & Us" | Defines AI slop as "fluent output without care," not "anything made with AI." Table of slop patterns (generic writing, unsupported claims, fake details, empty summaries, misleading images, hidden uncertainty). Contrasts a poor workflow (prompt → copy-paste → publish) with a better one (draft yourself → AI illustration → AI proofread only, not rewrite → always read final output), with a full worked example prompt for a "human in the driver's seat" illustration. Ends with discussion prompts and the motto "Human idea → AI assistance → human review → better human output." |

### 3. `using-llms/` — practical chatbot use
| File | Title | Content |
|---|---|---|
| `2000-01-01-overview.md` | Not only ChatGPT | Comparison table of 8 assistants: ChatGPT, Claude ("one of my favourite for code generation, especially using the Claude Code agent"), Perplexity, Google Gemini, Mistral AI, Meta LLaMA, Microsoft Copilot, DeepSeek (flagged: "not recommended online, but the model can be ran locally"). |
| `2000-01-02-prompt-engineering.md` | Prompt Engineering | The most technique-dense page in the course. Covers core principles (clarity/specificity, context provision, task decomposition) each with ❌/✅ before-after examples; four core techniques (role playing, few-shot learning, chain-of-thought — with a note that math is poorly handled and code generation is a better fallback, output formatting); further techniques (tree of thoughts, constitutional-AI-style prompting, negative prompting); a reusable `[ROLE]/[CONTEXT]/[TASK]/[FORMAT]/[CONSTRAINTS]` prompt template; and domain-specific examples for code generation and data analysis prompts. |
| `2000-02-01-chatgpt.md` | ChatGPT | Three advanced uses: (1) image generation — the site's own favicon was GPT-generated from QIB brand colors; (2) exploratory data analysis — worked example pasting a CSV of monthly active users and asking for visualizations; (3) custom GPTs — creating/browsing via chatgpt.com/gpts. |
| `2000-03-01-claude.md` | Claude | Three advanced uses: (1) image generation — note Claude can't do raster/photo images, only vector-style; (2) Projects — uploading reference PDFs as "project knowledge" (worked example: summarizing ABIF chromatogram format specs for a real GitHub project, `nim-abif`); (3) HTML page generation — full worked prompt for a single-page DNA reverse-complement tool (IUPAC-aware), with comparative output links for Claude vs ChatGPT vs local Ollama (Deepseek 70b). |
| `2000-04-02-perplexity.md` | Perplexity | Notes Perplexity's sourced/cited-answer approach; describes the Research and Labs buttons in its UI. Both "Research tasks" and "Labs" subsections are marked :construction: Work in progress. |
| `2000-05-02-duck_ai.md` | Duck.ai | Short page on DuckDuckGo's privacy-focused AI chat (proxies Claude 3.5 Haiku, Llama 4 Scout, Mistral Small 3 24B, GPT-4o mini) — no chat logging/training use, up to 30 recent chats stored locally on-device only. |

### 4. `local-ai/` — running models locally
| File | Title | Content |
|---|---|---|
| `2000-01-01-what-is-local-ai.md` | What is Local AI? | Defines local AI (privacy, custom workflows, RAG over local docs); cloud-vs-local comparison table; note on Apple Silicon GPUs making local inference viable on laptops. |
| `2000-01-02-gpt4all.md` | GPT4All | Desktop app overview (cross-platform, no-setup, curated model library); highlights the "LocalDocs" feature — pointing GPT4All at a folder so it can cite your own documents as sources, illustrated with a "what is amplikraken?" worked example. |
| `2000-01-03-ollama-python.md` | Ollama & Python | Ollama as CLI + local API server; install steps; basic CLI usage (`ollama pull qwen3:8b`, `ollama run`, `ollama list`); four Python code examples via the `ollama` package: simple chat, streaming responses, plain `generate()`, and a small "document analysis" helper function. |
| `2000-01-04-whisper-transcription.md` | Whisper.cpp (Transcription) | Local speech-to-text via whisper.cpp; build prerequisites (C++ compiler, Make/CMake, Git); model-size/quality/speed comparison table (tiny→large); basic CLI transcription commands. |

### 5. `literature/` — AI for literature research and scientific writing
| File | Title | Content |
|---|---|---|
| `2000-01-01-overview.md` | Overview | Positions Elicit/SciSpace as citation-safe vs. general chatbots (near-zero citation hallucination per a cited Nature-family study), but flags that their generated summaries are only ~80–90% accurate. Gives a 4-step practical approach: trust citations, verify content, treat AI summaries as drafts, combine with traditional methods. |
| `2000-01-02-elicit.md` | Elicit | Explains Elicit's 4-step pipeline (vector-search sourcing → LLM screening → data extraction → report writing, with the last step flagged as the weakest); includes a worked systematic-review-style prompt and a link to a live Elicit review output. |
| `2000-01-03-scispace.md` | SciSpace | (:construction: WIP) Describes SciSpace's broader "research agent" ambitions vs Elicit: AI Writer, paraphrasing, 2300+ citation formats, bulk PDF analysis, poster/webapp/video generation — with a caution that the "creative step should not be delegated to a token stirrer." |
| `2025-11-30-example.md` | An example | Worked case study: a real participant prompt ("Does *Ruminococcus gnavus* use mucin as a carbon source?") run through Elicit, SciSpace, and Perplexity side by side. Documents Elicit's exact screening criteria and 497-paper funnel, links a PDF research report and the live Elicit review; links SciSpace's tabular CSV exports (in `modules/extras/scispace/`) and its generated markdown report (`modules/extras/ruminococcus_mucin_insights.md`); links a Perplexity markdown/Word report. This is the source data/workflow for the `extras/` folder described below. |
| `2026-01-01-scientific-writing.md` | Scientific writing | Opens the "AI in manuscript writing" sub-arc. Comparison table of Nature/Elsevier/Science-AAAS/ICMJE policies (AI can't be an author; disclosure required; grammar-check exempt; AI images forbidden; reviewers must not upload manuscripts to AI). Introduces the traffic-light framework (green/yellow/red) used by the next three pages. |
| `2026-01-02-green.md` | :green_circle: Ethical uses | 6 sanctioned AI writing uses, each with example prompts: (1) clarity/flow polishing — includes a full bioinformatics methods-section worked example (fastp/Kraken2 draft → polished text with bracketed `[VERSION]`/`[REFERENCE GENOME]` placeholders instead of invented facts); (2) title brainstorming; (3) structure brainstorming for a Discussion section; (4) figure-legend drafting; (5) lay-summary generation; (6) paraphrasing for self-plagiarism avoidance. |
| `2026-01-03-yellow.md` | :yellow_circle: Caution | 4 risky-but-not-forbidden uses with safe-practice guidance: "write my introduction" (fabricated refs risk — ask for outline only), interpreting your own results (AI can't see your data), generating conclusions (use AI only as a critical reviewer of your draft), statistical reporting (never let AI choose/interpret stats, only reformat correct results). |
| `2026-01-04-red.md` | :red_circle: Never Do This | 7 forbidden practices with publisher-policy citations: pasting unpublished manuscripts into public AI tools, using AI text verbatim, listing AI as co-author, AI-generated figures/images, AI-generated references, uploading manuscripts for peer review, patient/participant data in AI tools. Includes Elsevier's disclosure-statement template, a worked "bad vs good" qPCR-results example (bad: AI invents a p-value and a fake citation; good: AI only trims wording of researcher-written text), a tool-choice table by writing task, and a final ethical-writer checklist. |

### 6. `coding/` — AI coding assistants and agents
| File | Title | Content |
|---|---|---|
| `2020-01-01-intro.md` | Coding with LLMs | Framing page: you own the final code; some assistants are "transparent" (you see/learn from generated code) vs. agentic tools that trade transparency for speed; assistants are also good for comments/docs/tests. |
| `2021-01-01-code.md` | Code from GPT | Chat-interface code help (write/debug/review/document/explain). Worked example: generating an HTML CV for Rosalind Franklin with specific fonts/colors, compared across ChatGPT, Claude, and local Ollama (gpt-oss:20b) outputs, plus an "Apple style" re-skin variant for each — used to illustrate how specificity changes results. Also covers generating small interactive HTML "applets" (word counter, ORF finder, reverse-complement tool — these live under `docs/examples/`). |
| `2021-02-01-agent-ide.md` | Agents (IDE) | IDE-embedded agents: VS Code + Copilot/Claude Code/ChatGPT plugins, and AI-first forks Cursor and Google Antigravity (with a screenshot and plan/to-do-list workflow description). |
| `2021-03-01-agent-cli.md` | Agents (CLI) | Terminal-based agent workflow (author's preferred approach): Claude Code CLI (Anthropic, needs API credit) and Crush (open source, multi-provider, can use local Ollama models with noted lower quality). Describes the run-command → see-output → fix loop, illustrated with a Claude Code screenshot. |
| `2021-04-01-agent-web.md` | Agents (Web) | Cloud/web agents: ChatGPT Codex working against a GitHub repo and opening PRs automatically (screenshots); GitHub Copilot explaining failed CI Action logs (screenshot from the author debugging this very site). |

### 7. `python-api/` — calling LLMs programmatically
| File | Title | Content |
|---|---|---|
| `2000-01-01-introduction.md` | Introduction | Motivates programmatic LLM access (batch processing, chained workflows, local integration, unattended automation). Compares OpenAI's and Anthropic's native SDKs vs. **OpenRouter** as a unified, OpenAI-compatible gateway to many providers/models with one API key — the module standardizes on OpenRouter for all following examples. Prerequisites table (Python 3.8+, `openai` or `openrouter` package, OpenRouter account/API key). |
| `2000-01-02-hello-world.md` | Hello World | Step-by-step first call: install `openrouter` SDK; securely store the API key (env var vs. `.env` + `python-dotenv`, with a `.gitignore` reminder); full minimal script sending a system+user message to `openai/gpt-4.1-nano`; reading `response.usage` for token counts/cost, and the `generations.get_generation()` audit endpoint; switching models by changing one string, with a cost/model reference table (GPT-4.1-nano, GPT-4o, Claude 3.5 Haiku/Sonnet 4, Gemini 2.5 Flash, Llama 4 Maverick, DeepSeek Chat); a `python-dotenv`-based variant of the script. |
| `2000-01-03-first-example.md` | First Example — Image Gallery | Full worked project: batch-describe a folder of images with a vision model and build an HTML gallery table. Includes the complete runnable Python script (image base64-encoding, a carefully engineered `SYSTEM_PROMPT` forcing structured JSON output — filename/title/description/category — with length and style constraints, `response_format={"type": "json_object"}`, HTML table generation, per-image error handling). Explicitly flags the script has a known path-related bug left as an exercise. Links the Gist source and a live demo gallery. |
| `2000-01-04-image-generation.md` | Image Generation | Full worked project: generating a *style-consistent* set of illustrations for a slide deck. Explains the consistency problem, then gives a reusable style-prompt template (flat vector, fixed hex palette, composition rules) plus a `list.txt`-driven Python script that loops subjects through `client.images.generate()` (DALL·E 3 via OpenRouter), sanitizes filenames, and saves numbered output images. Includes two alternate style-prompt presets (watercolour scientific illustration, dark-mode neon) and a rough cost note (~$0.50–0.80 for 10 images). |
| `2000-01-05-more.md` | More... | Short pointer list of advanced topics not covered hands-on: streaming responses, multi-step LLM chains, tool/function calling (flagged as needing a protected environment), RAG from Python, structured extraction into pandas, local models via Ollama as a drop-in replacement, rate-limiting/retry logic. |
| `2020-01-01-extras.md` | Extras | Links to two Gist sources (hello-world script, image-gallery script) and a live demo gallery. Also contains two full production prompts used to build actual site assets: (1) a detailed HTML/CSS/vanilla-JS prompt for a **print-ready API-key "voucher" generator** (A4 grid layout, cut guides, config block for eyebrow/fixed text/keys array — this is the prompt behind the untracked `vouchers.html` at the repo root); (2) a style prompt for the hand-drawn/flat-illustration look used in training-slide graphics (QIB brand colors). |

---

## Inactive folders (on disk, not in `course.yml` nav)

### `content/` — Course-in-a-Box template docs (generic, not AI-related)
Explains the Jekyll template mechanics, not course subject matter: `2000-01-01-markdown-and-media.md` (Markdown/GitHub preview workflow), `2000-01-02-homepage.md` (jumbotron customization), `2000-01-03-modules.md` (modules vs. submodules concept), `2000-01-04-submodules.md` (submodule file-naming convention `YYYY-MM-DD-name.md`).

### `customize/` — Course-in-a-Box template docs (generic)
`2000-01-01-single-pages.md` (standalone pages outside modules), `2000-01-02-top-menu.md` (editing `_includes/navigation.html`), `2000-01-03-custom-domain.md` (CNAME + DNS setup), `2000-01-04-google-analytics.md` (GA tracking ID setup), `2000-01-05-favicon.md` (favicon.io workflow), `2000-01-06-licensing.md` (CC BY-SA content license vs. MIT template license — clarifies not to edit the `LICENSE` file).

### `setup/` — Course-in-a-Box template docs (generic)
`2000-01-01-getting-started.md` (GitHub account/fork basics), `2000-01-02-required-setup.md` (forking the template, deleting `CNAME`, first-publish steps), `2000-01-03-course-template.md` (annotated directory-layout walkthrough of the whole repo, e.g. `_data`, `_includes`, `_layouts`, `modules`, `_config.yml`).

### `exercises/` — large unlinked exercise bank
Extensive, AI-generated-feeling reference/exercise material, each file organized as ~10 numbered "Exercise N" blocks with Objective/Task sub-items:
- `2000-01-01-prompting.md` — Prompting Exercises (basic construction, role-play/persona, few-shot, chain-of-thought, output formatting, advanced techniques, iterative improvement, domain-specific, ethics/bias, practical applications).
- `2000-01-02-brainstorming.md` — Brainstorming Exercises (ideation techniques, creative problem solving, analogical thinking, scenario planning, synthesis, stakeholder-centered ideation, constraints, trend combination, empathy-driven innovation, implementation planning).
- `2000-01-01-code-assistants.md` — Code Assistants reference (Copilot/CodeWhisperer/TabNine/Codeium overviews and pricing, IDE integration, prompt engineering for code, security considerations, TDD/refactoring patterns, domain applications, limitations).
- `2000-01-02-coding-agents.md` — Coding Agents reference (Devin, OpenDevin, SWE-agent, AutoGPT-for-code; agent architecture; web/mobile/data-science applications; DevOps automation; best practices; limitations).
- `2000-01-03-html.md` — HTML Exercises with AI (10 exercises: semantic structure, forms, responsive/grid layout, accessibility, PWA/web components, performance, CMS/e-commerce integration, validation/cross-browser testing, advanced layouts, a capstone landing page).
- `2000-01-04-python.md` — Python Exercises with AI (10 exercises: functions/classes, data processing/scraping, FastAPI, automation scripts, ML pipelines, testing/QA, async programming, GUI apps (Tkinter/Streamlit), performance optimization, a capstone web app + deployment).
- `2000-02-01-whisper.md` — Whisper.cpp deep-dive reference (no front-matter title) covering CLI parameters, audio preprocessing via FFmpeg, translation, timestamps/VAD, output formats (text/JSON/SRT/VTT), Python subprocess integration, batch processing, real-time transcription, performance tuning, troubleshooting.

None of these are linked from the active `intro`/`using-llms`/`coding` pages or from `course.yml` — treat as draft/reference material, not live course content.

### `extras/` — supporting data files (not a renderable module page)
Backing files for the `literature` module's `2025-11-30-example.md` case study:
- `ruminococcus_mucin_insights.md` — a SciSpace-generated research-synthesis report on whether *Ruminococcus gnavus* metabolizes mucin (growth assays, enzymatic evidence, metabolic pathway, in vivo/ecological relevance sections, each with bracketed numeric citation markers `[1]`…`[8]`).
- `combined_ruminococcus_gnavus_mucin_utilization.csv` — combined literature-search results.
- `scispace/` — 10 CSV exports from SciSpace/PubMed/Google Scholar searches on the same topic (referenced individually from `literature/_posts/2025-11-30-example.md`).
- `agent-artifacts-zip_...zip` — a zipped bundle of agent-generated artifacts (contents not inventoried here).

---

## Cross-cutting notes for anyone editing this content

- **Iconography convention** (defined in `about/2000-01-01-the-course.md`): `:arrow_right:` = further reading, `:bulb:` = key point, `:notebook:` = exercise, `:construction:` = work in progress. Several pages (`intro/limitations-of-llms`, `literature/scispace`, `using-llms/perplexity`) are explicitly marked WIP.
- **Live external examples**: many pages link out to standalone demo pages under `docs/examples/` (e.g. `revcompl.html`, `wc.html`, `orf.html`, the Rosalind Franklin CV variants) generated as course examples — see root `CLAUDE.md` for how `examples/` is structured.
- **`about/the-course.md`** is the canonical source for the official course learning outcomes and audience — check it before rewording course-level claims elsewhere.
- If re-activating `exercises/`, `content/`, `customize/`, or `setup/` in the nav, add the folder name to the `modules:` array in `docs/_data/course.yml`.
