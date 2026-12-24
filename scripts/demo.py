"""Offline demo: replay a fixture call through the live graph and print what the customer would get.

    python scripts/demo.py                       # the fake bank call (Hero 1)
    python scripts/demo.py fx_real_bank_callback # a real bank callback: no alert

No network, no keys, nothing sent. The tools are in-memory fakes, a keyword check stands in for the Nemotron
Guardian, and wording and planning use the template fallbacks, so this shows the flow, not detection quality.
"""

from __future__ import annotations

import logging
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from contracts.events import EvalCase  # noqa: E402
from services.agents.graph.runner import Session  # noqa: E402
from services.agents.graph.stubs import fake_tools, offline_structured  # noqa: E402
from services.agents.nodes.during import keyword_guardian  # noqa: E402

FIXTURES = ROOT / "evals" / "fixtures"


def main() -> int:
    logging.disable(logging.CRITICAL)  # offline, every LLM node logs that it fell back to its template
    name = sys.argv[1] if len(sys.argv) > 1 else "fx_hero1_fake_bank"
    cases = {}
    for path in FIXTURES.glob("*.json"):
        case = EvalCase.model_validate_json(path.read_text(encoding="utf-8"))
        cases[case.session_id] = cases[path.stem] = case
    if name not in cases:
        print(
            f"unknown fixture {name!r}. Choose from: {', '.join(sorted(k for k in cases if k.startswith('fx_')))}"
        )
        return 2

    case = cases[name]
    session = Session(case.session_id, fake_tools(), guardian=keyword_guardian, structured=offline_structured)
    print(f"Replaying {case.session_id} (offline, fake tools)\n")
    top = None
    for event in case.events:
        for _, update in session.feed(event):
            for alert in update.get("alerts", []):
                top = alert
                print(f"t={alert.t:>4.0f}s  {alert.level.name.upper():<7}  {alert.reason}")
                for number, button in enumerate(alert.buttons, 1):
                    print(f"{'':16}[{number}] {button.replace('_', ' ')}")

    state = session.state()
    print(f"\nHighest alert: {top.level.name if top else 'none'}")
    if state.user_choice:
        print(f"Customer chose: {state.user_choice.replace('_', ' ')} (scripted in the fixture)")
    if state.plan:
        print("After the call:")
        for step in state.plan:
            note = " (simulated account hold)" if step.name == "lock_account" else ""
            print(f"  {step.name.replace('_', ' '):<24}{step.status}{note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
