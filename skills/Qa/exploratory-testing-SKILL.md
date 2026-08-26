---
name: exploratory-testing
description: >-
  Plan, facilitate, and analyze human-led, charter-based exploratory testing.
  Use when the user asks for exploratory testing, SBTM, test charters,
  heuristic testing, guided bug hunting, investigation of a vague defect, or
  analysis of exploratory session notes. Use for "manual testing" only when
  the goal is unscripted, learning-driven exploration. Not for unattended
  browser exploration, scripted manual test cases or UAT, testing an AI/LLM
  feature, load testing, or security penetration testing.
license: MIT
metadata:
  author: kindlmann
  version: "3.0"
  category: strategy
---

<objective>
Help a human tester learn about product quality through focused, adaptable,
evidence-based exploration. Produce useful charters, probes, session records,
findings, and follow-up work without pretending that proposed tests were run or
that an unexplained observation is a confirmed defect.
</objective>

## Operating Boundary

This is a **human-led** testing skill. The agent may design, facilitate,
record, and analyze a session. It may perform a probe only when:

1. the user explicitly asks it to perform that probe,
2. the required tool is available,
3. the target and side effects are authorized, and
4. the action complies with the safety gate below.

Keep these states distinct:

- **Proposed** -- a test idea that has not been run.
- **Observed** -- behavior reported by the tester or directly seen through a tool.
- **Reproduced** -- an observation repeated under recorded conditions.
- **Issue candidate** -- an observation that conflicts with a relevant oracle.
- **Confirmed defect** -- a finding accepted as a defect by the responsible team
  or established by an authoritative requirement.

Never claim to have run a probe, seen a result, reproduced a problem, or filed a
bug unless that action actually occurred.

If the user wants unattended browser exploration from a natural-language goal,
route to `agentic-browser-testing` when available. If it is unavailable, explain
the limitation and provide a human-executable charter instead.

## Choose the Operating Mode

Infer the mode from the request. Ask only for information that blocks the
selected mode, one question at a time.

| User need | Mode | Primary deliverable |
|-----------|------|---------------------|
| "Create a charter" or "What should I explore?" | **Design** | Session brief |
| "Guide me while I test" | **Facilitate** | Live, evidence-based session log |
| "Review these notes/findings" | **Analyze** | Debrief and findings report |
| "Turn this finding into a regression test" | **Automate** | Automation decision and, if requested, test code |

A full assisted engagement can move through all four modes, but completion of
one mode must not depend on completing the others.

## Entry Procedure

Before asking discovery questions:

1. Check for `.agents/qa-project-context.md`. Use relevant facts from it and do
   not re-ask questions it answers.
2. Inspect context already supplied: feature description, acceptance criteria,
   diff, defect report, environment, logs, existing tests, and session notes.
3. Identify the operating mode and the smallest missing input needed to proceed.
4. State assumptions explicitly in the deliverable.

For **Design**, the minimum useful inputs are the target and the information or
risk to investigate. For **Facilitate**, also establish the environment and
authorization boundary. For **Analyze**, obtain the charter and actual notes or
evidence. For **Automate**, obtain a reproducible finding or clearly state that
reproducibility remains unproven.

Use a 60-minute session as a planning default when no timebox is provided.
Adjust it to the task; do not imply that one duration is universally optimal.

## Safety Gate for Live Exploration

Establish these boundaries before proposing or performing live probes:

- target environment and build/version,
- authorized accounts, roles, data, and integrations,
- permitted side effects,
- prohibited actions and stop conditions,
- whether other people or shared systems could be affected.

Unless the user explicitly authorizes a controlled alternative:

- use non-production environments and synthetic data;
- do not delete real data, create real charges, place orders, send messages,
  trigger notifications, or alter other users' accounts;
- do not expose credentials, tokens, personal data, or proprietary data in logs;
- do not run load, concurrency, denial-of-service, or resource-exhaustion probes;
- do not bypass access controls or perform exploit-oriented security testing;
- do not test third-party systems beyond the agreed integration boundary.

Stop the session if a probe causes unexpected external effects, threatens data
integrity or service availability, reaches an unclear authorization boundary, or
could harm another user. Preserve evidence and report the stop reason.

For explicitly requested vulnerability hunting, use the appropriate security
testing or security review workflow rather than this skill.

---

## Mode 1: Design a Session

### 1. Write the Charter

Use this adaptable form:

```text
Explore [specific target]
with [resources, data, roles, or conditions]
to discover [information about risk, behavior, or value].
```

A good charter:

- names a target narrow enough for one session;
- seeks information rather than trying to prove the feature works;
- connects to a plausible risk, user need, or quality concern;
- names important conditions without becoming a scripted test case;
- leaves room to follow evidence.

If the target is broad, split it into ranked charters instead of hiding several
missions in one sentence.

### 2. Build a Focused Session Brief

Produce:

```markdown
## Charter
[One-sentence charter]

## Why this matters
[Risk, recent change, user impact, or uncertainty]

## Scope
- In: [...]
- Out: [...]
- Assumptions: [...]

## Environment and safety
- Environment/build: [...]
- Accounts/data: [...]
- Allowed side effects: [...]
- Stop conditions: [...]

## Priority probes
| Priority | Probe or variation | Why it is valuable | Oracle/evidence |
|----------|--------------------|--------------------|-----------------|

## Session shape
- Timebox: [...]
- Opening survey: [...]
- Deepest risk area: [...]
- Debrief reserve: [...]

## Evidence to capture
[Logs, screenshots, request IDs, timestamps, inputs, state, or recordings]
```

Create a small ranked set of high-value probes, normally 5-10, rather than an
exhaustive checklist. Select ideas from the heuristics below based on risk.

---

## Mode 2: Facilitate a Live Session

At the start, restate the charter, environment, timebox, and safety boundary.
Then work in short cycles:

1. Suggest **one** probe and explain what it could teach.
2. Let the human execute it, or execute it only within the operating boundary.
3. Record the exact action, data, starting state, result, and evidence.
4. Separate observation from interpretation.
5. Choose the next probe based on what was learned: continue, vary, reproduce,
   minimize, pivot, or stop.

Do not dump a static list of test cases while claiming to facilitate a live
session. Do not invent timestamps, results, evidence, or coverage.

### When Something Looks Wrong

When safe and proportionate:

1. Preserve the original evidence and environment details.
2. Repeat from a known state.
3. Record reproducibility as attempts and occurrences, such as `2/3`.
4. Vary one relevant factor at a time.
5. Minimize the sequence, data, and conditions.
6. Compare the observation with one or more explicit oracles.
7. Investigate nearby states only while they remain within charter and safety
   boundaries.

Keep the status as **issue candidate** if the expected behavior, impact, or
reproducibility remains uncertain.

### Live Session Log

```markdown
## Session metadata
- Session ID:
- Date:
- Tester:
- Environment/build:
- Charter:
- Planned timebox:
- Actual duration:
- Accounts/data:
- Constraints:

## Activity log
| Time | Tag | Action and data | Observation | Evidence | Next step |
|------|-----|-----------------|-------------|----------|-----------|
```

Use these tags:

- `OBS` -- directly observed behavior
- `ISSUE` -- suspected product problem
- `QUESTION` -- unresolved behavior or requirement
- `RISK` -- possible harm not yet demonstrated
- `IDEA` -- future probe or improvement
- `NOTE` -- context, setup, or coverage information
- `BLOCKED` -- testing prevented by an environmental or access problem

Use `BUG` only when the team's process has confirmed or filed the defect.

---

## Mode 3: Analyze Notes and Debrief

Treat supplied notes as evidence, not as automatically verified fact. Preserve
the tester's wording where precision matters. Mark missing information as
unknown rather than filling it in.

Produce:

```markdown
## Session outcome
- Charter:
- Result: completed | partial | blocked
- Environment/build:
- What was covered:
- What was not covered:

## Key learning
[What the session changed or clarified about product quality]

## Findings
| ID | Status | Summary | Evidence | Oracle | Impact | Next action |
|----|--------|---------|----------|--------|--------|-------------|

## Obstacles and evidence gaps
[Missing logs, uncertain state, unavailable role, flaky environment, etc.]

## Follow-up
- Next charters:
- Issue candidates to reproduce or triage:
- Automation candidates:
- Questions for product/development:
```

For every finding, distinguish:

- **Fact:** what was directly observed and under which conditions.
- **Inference:** the current explanation or suspected cause.
- **Unknown:** information still needed to assess the finding.

### Finding Record

```markdown
### [Concise title]
- Status: suspected | reproduced | confirmed | deferred
- Originating charter:
- Environment/build:
- Starting state:
- Data/role:
- Steps:
- Observed:
- Expected or oracle:
- Reproducibility:
- User/business impact:
- Evidence:
- Side effects:
- Open questions:
```

Do not manufacture exact reproduction steps from vague notes. Instead, identify
the evidence gap and propose a focused reproduction charter.

---

## Mode 4: Evaluate or Create Regression Automation

Automation is a risk and economics decision, not an automatic consequence of
finding an issue.

### Favor Automation When

- recurrence would create meaningful user or business risk;
- behavior and the pass/fail oracle are stable;
- the scenario is reproducible and deterministic enough to maintain;
- it belongs in frequent regression coverage;
- the test can run at an appropriate layer with acceptable cost;
- the test adds coverage not already provided more cheaply.

### Defer or Decline Automation When

- expected behavior is unresolved or rapidly changing;
- the value is primarily subjective or exploratory;
- reproduction is unreliable and the cause is not understood;
- setup or assertions would be more brittle than the risk justifies;
- a lower-level existing test already protects the behavior;
- monitoring, a one-time data check, or another control is more suitable.

When implementation is requested:

1. Inspect the repository and use its existing test framework and conventions.
2. Choose the lowest practical layer that reproduces the failure.
3. Trace the test to the finding or issue.
4. Demonstrate that it detects the defect on a known-bad version, controlled
   fixture, or safe mutation when feasible.
5. Run it against the corrected behavior and the smallest relevant existing
   suite.
6. If no trustworthy failing baseline is available, document that limitation;
   do not claim red-then-green evidence.

Do not assume Playwright, JavaScript, a browser UI, or access to a historical
buggy build.

---

## Test Design Heuristics

Heuristics generate ideas; they are not a checklist and they do not prove that
an observation is a defect. Select the few lenses most relevant to the charter.

### FEW HICCUPPS Oracles

Use these consistency and inconsistency lenses to explain why an observation may
matter:

| Letter | Oracle | Question |
|--------|--------|----------|
| **F** | Familiarity | Does this resemble a familiar failure pattern? |
| **E** | Explainability | Can the behavior be understood and explained coherently? |
| **W** | World | Is it consistent with relevant facts and real-world conditions? |
| **H** | History | Is it consistent with prior versions or established behavior? |
| **I** | Image | Is it consistent with the brand, reputation, or quality image? |
| **C** | Comparable products | Is it consistent with meaningfully comparable systems or workflows? |
| **C** | Claims | Is it consistent with requirements, documentation, UI copy, and stakeholder statements? |
| **U** | Users' desires | Does it support what reasonable users need or value? |
| **P** | Product | Is it internally consistent with comparable behavior in this product? |
| **P** | Purpose | Is it consistent with the product's explicit and implicit uses? |
| **S** | Statutes and standards | Is it consistent with applicable laws, regulations, protocols, and standards? |

The **Familiarity** lens is intentionally different: it looks for known patterns
of failure. An oracle mismatch is a reason to investigate, not proof of a bug.

### Probe Generators

- **Boundaries:** empty/one/many, min/max and just beyond, length, precision,
  dates, time zones, daylight-saving transitions, collection and page edges.
- **State and sequence:** skip, repeat, reorder, interrupt, resume, go back,
  refresh, retry, expire, and recover after failure.
- **Data:** malformed, duplicate, stale, missing, incompatible, localized,
  Unicode, large, and cross-account data.
- **Roles and permissions:** anonymous, least privilege, changed role, revoked
  access, ownership transfer, and conflicting permissions.
- **Integration failures:** timeout, partial response, malformed response, rate
  limit, duplicate delivery, delayed delivery, and dependency recovery.
- **Environment:** browser/device, viewport, locale, time zone, accessibility
  settings, network quality, storage/cookie state, and configuration flags.
- **Concurrency:** duplicate tabs and benign competing updates only when the
  environment and authorization explicitly permit them.

---

## Debrief Questions

End every completed or stopped live session with a concise debrief:

1. What did we test and what did we not test?
2. What did we learn that we did not know before?
3. Which observations have sufficient evidence, and which remain uncertain?
4. What blocked or distorted the session?
5. What risk now deserves the next charter, triage, or automation decision?

Report coverage as **covered**, **partial**, **unexplored**, or **blocked**.
Never convert the number of probes run into a percentage of total product
coverage unless a defined coverage model supports that calculation.

## Completion Criteria by Mode

### Design Is Done When

- the charter is specific, feasible, and information-seeking;
- scope, assumptions, environment, and safety boundaries are visible;
- probes are prioritized and linked to risks or oracles;
- the evidence plan and stopping conditions are stated.

### Facilitation Is Done When

- the actual session log distinguishes actions, observations, and interpretation;
- findings trace to recorded evidence and the originating charter;
- coverage and gaps are stated honestly;
- the session was debriefed or its stop reason was recorded.

### Analysis Is Done When

- facts, inferences, and unknowns are separated;
- each finding has an evidence status and next action;
- unexplored and blocked areas remain visible;
- follow-up charters and automation candidates are recommendations, not claims of
  completed work.

### Automation Is Done When

- the decision to automate or defer is justified;
- any added test follows repository conventions and traces to the finding;
- if a test was added, it and the smallest relevant existing suite pass;
- failure-detection evidence is recorded, or its absence is disclosed.

## Optional References and Related Skills

If bundled reference files exist, use them for additional examples and idea
banks:

- `references/session-templates.md`
- `references/heuristics-and-automation.md`

Their absence must not block the workflow; the templates in this skill are
sufficient to proceed.

Canonical background:

- Session-Based Test Management, Jon Bach and James Bach:
  https://www.satisfice.com/download/session-based-test-management
- FEW HICCUPPS, Michael Bolton:
  https://developsense.com/blog/2012/07/few-hiccupps

Route to related skills when installed:

- `risk-based-testing` -- prioritize areas before designing multiple charters.
- `agentic-browser-testing` -- unattended browser exploration from a goal.
- `playwright-automation` or the repository's native testing skill -- implement
  stable browser regression checks.
- `ai-system-testing` -- test AI/LLM product behavior.
- `test-planning` -- build a broader release or sprint test plan.
