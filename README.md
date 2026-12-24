# Guardian

Built for T-Mobile's Safe Signal challenge at HackUTD 2026.

**Scam protection for the part of the call a spam label can't cover: the conversation itself.**
A prototype built overnight on November 7 and 8, 2026.

The code, package names, deployed URLs and on-screen text use "safe-signal" or "Safe Signal", after the challenge name.

**Devpost:** [xoxo-jsp9bv](https://devpost.com/software/xoxo-jsp9bv) · **Demo video:** [YouTube](https://www.youtube.com/watch?v=YUjC0lZ079k)

Submitted code: tag [`hackutd-2026-submission`](https://github.com/karthikyammanur/hackutd_26/tree/hackutd-2026-submission). Later commits are post-hackathon cleanup (README, docs, lint, offline demo); no behavior changes.

Guardian follows a call that is not already labelled as a scam. It combines what the caller asks for (card
details, a one-time code, money moved to a "safe" account) with what happens on the phone (a bank code arriving
mid-call, a SIM change attempt), warns the customer with a reason and three choices, and never hangs up. After
the call it runs follow-up steps: account hold (simulated), callback, recovery message and evidence summary.

This is a hackathon demo, not a carrier integration.

## Why

Carriers label known spam before it rings, but a scam on an unlabeled call succeeds in the conversation itself.
T-Mobile also offers banking (T-Mobile Money,
[announced in 2025](https://www.androidauthority.com/t-mobile-money-migration-t-life-3581990/) as moving into
T-Life), putting it close to both the call and the account a scammer wants.
Guardian covers the call before (screen the number), during (warn the customer) and after (follow up).

![Console during a scripted test call, at the alert](docs/images/console-live-call.png)

<p>
  <img src="docs/images/tlife-warning.png" alt="T-Life demo showing a warning banner" width="260">
  <img src="docs/images/tlife-alert.png" alt="T-Life demo showing the full-screen alert with three buttons" width="260">
</p>

*Screenshots are from a local build playing scripted calls, not a live call. The console's scripted diagram shows
Jev rating the danger. The live backend on this branch does not use Jev: it uses rule-based scoring. The T-Life
screens are a web mock made for this demo, not T-Mobile's app.*

## Try it offline

No keys, no network, nothing sent. Python 3.11 or newer.

```
pip install -e ".[dev]"
python scripts/demo.py                        # fake bank call: nudge, whisper, alert, follow-up
python scripts/demo.py real_bank_callback     # real bank callback: no alert
```

## How it works

Guardian is the whole product. **Call Guardian** is one node in its agent graph: the one where Nemotron reads the
conversation for risky asks.

```mermaid
flowchart LR
  CALL[ElevenLabs scam-simulator call] -- transcript, polled --> API[FastAPI]
  PHONE[Android app: bank code arrived] -- sender type only --> API
  API --> G[LangGraph graph]
  G --> GUARD[Call Guardian: Nemotron flags risky asks]
  G --> SCORE[Rule-based scorer]
  SCORE --> ALERT[iMessage alert with 3 choices]
  G --> AFTER[After the call: Nemotron planner]
  AFTER --> CB[Callback, recovery, evidence]
  WEB[Web console] -- starts and watches calls --> API
  WEB -- pre-written notices --> TLIFE[T-Life demo]
  SIMUI[Simulate and Evidence pages] --> SANDBOX[Sandbox test bench on Brev]
```

| Part | Where |
| --- | --- |
| Agent graph, Nemotron client, prompts, tool adapters | `services/agents/` |
| API and live-call bridge | `services/api/` |
| Decision rules and signals (see the note below) | `services/agents/decision/`, `signals/` |
| Data, eval scorer, Lean proofs | `data/`, `evals/`, `proofs/` |
| Web console and T-Life demo | `apps/web/`, `apps/t-life/` |
| Sandbox test bench and evidence store | `sandbox/` |
| Android app and Photon sidecar | `spikes/` |

Stack: Python, FastAPI, LangGraph, NVIDIA Nemotron on vLLM, ElevenLabs, Photon, React, TypeScript, Cloudflare
Workers, Android (Java), Lean 4.

**Not connected:** the live graph scores calls with simple stand-ins in `services/agents/graph/stubs.py`. The
fuller decision rules and signal code (`decision/`, `signals/`), which the Lean proofs model, are used by the eval
replay and tests only.

## Results

**MEASURED** rows were run from this repository on December 23, 2026. **CLAIMED** rows are copied from files
written during the hackathon and were not re-run.

### What works

- **Tests (MEASURED):** 567 passed, 0 failed, 17 skipped because they need the Nemotron servers. Covers the Python,
  web, T-Life and sandbox suites.
- **Agent graph:** 15 nodes covering the call and the follow-up.
- **Fixture replay (MEASURED, offline keyword check):** alerts on both scam calls and stays quiet on the real bank
  and real T-Mobile care calls. A doctor's office call gets a silent on-screen nudge.
- **Live phone tests (from team testing notes, not otherwise recorded in this repository):**
  - A replay of the fake bank call with real adapters delivered the alert text to a teammate's phone, the reply "1"
    reached the API, the recovery text arrived, and the follow-up call rang that phone.
  - A separate bridge test against the live API reached `alert`.
  - **A full live ElevenLabs call during judging is unconfirmed.**

```
python -m services.agents.graph.runner evals/fixtures --offline --show
```

### Detection on the frozen eval set (125 synthetic calls: 70 scam, 55 benign)

| Pipeline | Scams reaching `alert` | Benign calls reaching `alert` | Kind |
| --- | --- | --- | --- |
| Live graph, offline keyword check instead of Nemotron | 14.3% (10/70) | 1.8% (1/55) | MEASURED |
| Decision rules + regex stand-in (not wired into the live graph) | 47.1% (33/70) | 1.8% (1/55) | MEASURED |
| Decision rules, signals only | 14.3% (10/70) | 0.0% (0/55) | MEASURED |

The target was 80%, and none of these reach it. **The live graph with the Nemotron Call Guardian was never scored
on this set.**

```
python -m services.agents.graph.runner data/eval --offline --preds preds.jsonl
python evals/replay.py --cases data/eval --flags keyword --out preds.jsonl     # or --flags none
python evals/run_eval.py --cases data/eval --preds preds.jsonl
```

### Speed

| Metric | p50 / p95 | Kind |
| --- | --- | --- |
| Graph, per event, offline without a model | 5 / 7 ms | MEASURED |
| Nemotron fast call | 383 / 1696 ms | CLAIMED, `PROGRESS.md` |
| Nemotron deep call | 712 / 1634 ms | CLAIMED, `PROGRESS.md` |
| Call Guardian check (12 checks) | 546 / 1137 ms | CLAIMED, `PROGRESS.md` |

### Sandbox

A third-party model (Jev) in our sandbox, not the live pipeline: 99.1% of scams and 14.6% of benign cases rated
dangerous (CLAIMED). Details and limits: [docs/sandbox-results.md](docs/sandbox-results.md).

## What is simulated

- Account holds (SIM, port-out, forwarding) are in-memory fakes.
- Evidence and verified numbers for live calls are held in memory. There is no live database.
- The console's test calls and background calls are scripted animations.
- The "Simulate scam" button injects a fake bank code, a SIM change attempt and made-up digits into a real call.
- This code writes no transcript to disk, but ElevenLabs keeps the call transcript and turn text goes to Nemotron.

## Development

```
pip install -e ".[dev]"
npm install -g pyright
(cd apps/web && npm ci)
./checks/check.sh                              # lint, types, contracts, Python tests (Git Bash on Windows)
python -m pytest sandbox/worker/tests          # sandbox suites need: pip install -r sandbox/requirements.txt
(cd apps/web && bun test tests && npm run build)
(cd apps/t-life && npm ci && bun test tests && npm run build)
```

`npm run dev` in `apps/web` forwards T-Life notices to the team's deployed demo (see `vite.config.ts`). Running the
real call path needs ElevenLabs, Photon and Nemotron accounts: see [docs/integrations.md](docs/integrations.md).

## Team

| Who | Built |
| --- | --- |
| [karthikyammanur](https://github.com/karthikyammanur) | Agent graph and nodes, Nemotron client and prompts, API and live-call bridge, Photon and ElevenLabs adapters, Android app, connecting the console to real calls |
| [aarohCodes](https://github.com/aarohCodes) | Decision rules, caller screen and signal watcher, synthetic data and eval set, red-team tests, Lean proofs |
| [Berny-ft](https://github.com/Berny-ft) | Web console, T-Life demo, sandbox test bench and evidence store |
| [praditya](https://github.com/pfarell) | Live-listening work in their own clone, not included in this repository |

Many commits were written with AI coding assistants; see the co-author trailers in the git history.
