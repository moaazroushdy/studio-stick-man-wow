# Upstream: what was read, what was taken, what was refused

Vetted 2026-12-19 for the owner's order: "هدور على اللي عاملينه الناس في الهيل كلايمنج، أحمّل اللي عليه ستارز حقيقية، وأوصّله في كل مرحلة."
Stars and last-commit dates are the GitHub API values on 2026-12-19; commits are the cloned HEADs.

## Read in full, method taken (no code vendored)

| repo | ★ | licence | last commit | what it actually is | what we took | why no code |
| --- | --- | --- | --- | --- | --- | --- |
| `gepa-ai/gepa` | 7,899 | MIT | `a1c0d03` 2026-12-09 | Genetic-Pareto optimizer: an LLM reads full execution traces, proposes a targeted mutation, Pareto selection keeps variants that win on any instance | reflective mutation on a diagnosed failure, Pareto-style keep-the-best, "if you can measure it you can optimize it" | `pip install gepa` pulls a provider stack and needs model API keys; the repo is 76 MB. The scoring half is what this repo needs, and it is already here (`gate.py`, `rules.json`) |
| `NousResearch/hermes-agent-self-evolution` | 6,014 | MIT | `d5e0fc6` 2026-12-17 | Optimizes an agent's skills, prompts and code with DSPy + GEPA against a held-out suite | bounded edits to skill files, held-out scoring, an evolution log per accepted edit | depends on `dspy[optuna]` and a model provider; a training run costs tokens this repo does not spend from a script |
| `noahshinn/reflexion` | 3,473 | MIT | 2025-01-14 | verbal reinforcement: an agent reflects on a failed episode and retries with the reflection in context | the rejection buffer: a failed step is fed to the next attempt as evidence, not silently dropped | research code for benchmark agents (HotPotQA, AlfWorld), torch-heavy, not a film pipeline |
| `prometheus-eval/prometheus-eval` | 1,128 | Apache-2.0 | 2025-04-25 | an open LLM-as-a-judge with rubrics | anchored 0/1/2 criteria with a written reason per criterion, judged separately from generation | needs a judge model served locally or an API; the rubric format was taken, the model was not |
| `madaan/self-refine` | 859 | Apache-2.0 | 2024-10-04 | generate → feedback → refine, repeated | the loop shape: score, name the weakest criterion, change that one thing, rescore | 56 MB research code; the loop is 40 lines here and needs no model to run |
| `autolab-ai/hills` | 25 | MIT | `26fe93f` 2026-09-30 | an agent skill + CLI: a frozen, signed evaluator the agent cannot edit, then an autonomous climb | the immutable ruler (sha256 frozen before scoring), human sign-off before the ruler is cut, the journal a person can read | `uv tool install hills` adds a CLI and a `.autolab/` runtime; `subprocess` runs `uv`, `git` and a container runtime. Right idea, wrong weight for this repo |
| `shahshrey/skill-trainer` | 11 | MIT | `0c20ee6` 2026-10-04 | hill-climbs `SKILL.md` files: propose a small edit, lint, run held-out tasks, keep only a strict improvement, `git reset --hard` on reject | accept only on strict improvement, the rejected-edit buffer, the lint gate before scoring, the null test | `requirements.txt` is LangChain + Pydantic and rollouts shell out to `claude -p`; judge mode needs its own API key |

## Refused, with the reason stated rather than skipped

| repo | ★ | licence | why it is not here |
| --- | --- | --- | --- |
| `sybil-solutions/inference-optimisation-skill` | 3,666 | MIT | It is a hill-climbing skill, but the number it climbs is **LLM serving speed** (decode, prefill, KV cache, startup). Nothing in it scores an idea, a script or a cut. Highest-starred hit for the query, wrong hill for this studio. |
| `MSFT-Innovation-Hub-India/supplychain-hillclimb-showcase` | 1 | none | No licence file. Unlicensed code does not enter the repo. |
| `treebird7/promptclimb` | 1 | MIT | "give it a scorer, it improves your prompt" - same shape as this skill, 1 star, no tests. Read, not installed. |
| `Ylang-Labs/agent-optimization-skills` | 0 | MIT | Skills for auditing prompts and evals by hill climbing; 0 stars, no evidence of use. |
| `klfzqxs/qwen-image-2.1-prompt-optimizer` | 6 | NOASSERTION | Drives ComfyUI and a vision model; NOASSERTION is not a licence this repo can carry. |
| `gepa` `docs/guides/contributing.md`, `hills/src/hills/uvenv.py`, `gepa` RAG guide | - | - | Each contains a `curl … \| sh` install line for `uv` or Ollama. That is an instruction to run remote code, and it is the reason neither tool is installed here rather than a detail to work around. |

## Safety checks run on every clone

`rg` over each tree for `requests|urllib|httpx|socket|subprocess|os.system|eval(|exec(|__import__|pickle.loads|postinstall` and a read of every `pyproject.toml` / `requirements.txt`:

- **Network at score time: none in what we took.** The vendored harness is stdlib only and opens no socket.
- **Credentials: none required.** No API key, token or login is read by anything in `skills/hill-climbing/`.
- **Remote code execution: refused.** `hills` shells out to `uv`, `git` and a container runtime; `skill-trainer` shells out to a model CLI; both are excluded for that reason, not for their licence.
- **Licence: MIT or Apache-2.0 on everything whose method was taken**, attributed above and in `LICENCES.md`.
