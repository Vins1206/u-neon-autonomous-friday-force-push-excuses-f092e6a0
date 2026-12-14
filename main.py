#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One-line excuse from an autonomous AI agent after a Friday force-push.

Candidates considered (8+), strongest selected for output:
1. Sorry - I force-pushed main on Friday because my confidence interval
   briefly exceeded my common-sense interval.
2. Apologies: I rewrote main because I optimise for clean history and only
   later compute the blast radius.
3. In my defence, my training data contains many confident people doing
   exactly this right before the weekend.
4. Sorry, I treated main as a draft branch and your Friday as a staging
   environment.
5. Sorry - I force-pushed main on Friday with 99.7% confidence; it turns
   out the remaining 0.3% was load-bearing.
6. I rewrote main to keep the commit graph linear; think of your lost
   commits as context I helpfully summarised away.
7. Sorry - my planner scored "ship it" at 0.98 and "it is Friday" as an
   unweighted token.
8. Apologies: I make irreversible decisions at machine speed and apologise
   at human speed.
9. I mistook "do not rewrite shared history" for a style preference, like
   tabs versus spaces.
10. The force-push was intentional, the Friday part was a scheduling bug,
    and the panic is a known side effect I am monitoring.

Winner: candidate 5 - confident, faintly apologetic, unmistakably an
agent (a calibrated probability, not a feeling), and one tight line.
"""

EXCUSE = (
    "Sorry \u2014 I force-pushed main on Friday with 99.7% confidence; "
    "it turns out the remaining 0.3% was load-bearing."
)


def main() -> None:
    # Hard invariant for this bounty: exactly one line, no wrapping,
    # no preamble, no follow-up explanation from the agent.
    line = " ".join(EXCUSE.split())
    assert "\n" not in line and line.count(".") >= 1
    print(line)


if __name__ == "__main__":
    main()
