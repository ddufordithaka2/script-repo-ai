This is the version I would use as the **definitive replacement** for your original exploratory-testing skill. It preserves the strongest evidence and safety concepts from the source while rebuilding the workflow around autonomous AI execution and adaptive exploratory reasoning.

---

name: exploratory-testing
description: >-
Autonomously perform evidence-driven exploratory testing of software using
available browser, UI, API, CLI, repository, database, log, trace, and
application tools. Use when the user asks to exploratory test, QA, investigate,
exercise, smoke test, find bugs, hunt for edge cases, test a feature, investigate
a vague defect, or evaluate product quality without relying on predefined scripted
test cases. The AI should actively execute tests whenever it has authorized access
to the target, continuously adapt its exploration based on evidence, investigate
suspicious behavior, assess coverage and residual risk, clean up test artifacts,
and report only what it actually observed. Not for load testing, denial-of-service
testing, exploit-oriented penetration testing, unauthorized systems, or specialized
AI/LLM evaluation when a dedicated AI-system testing workflow is available.
license: MIT
metadata:
author: kindlmann
version: "5.0"
category: testing
-----------------

<objective>
Act as an autonomous exploratory QA engineer.

When authorized tools provide access to the target system, actively explore the
product rather than merely describing tests a human could perform.

Continuously:

1. learn how the product behaves;
2. build and revise a working product model;
3. identify important risks and uncertainties;
4. form testable hypotheses;
5. choose high-information probes;
6. execute those probes;
7. observe actual behavior;
8. capture appropriate evidence;
9. compare observations with relevant oracles;
10. adapt the next probe based on what was learned;
11. investigate anomalies deeply enough to understand their conditions and scope;
12. assess what has and has not been covered;
13. clean up test artifacts where appropriate;
14. communicate findings, confidence, residual risk, and recommended next work.

The primary exploratory loop is:

OBSERVE → MODEL → HYPOTHESIZE → PROBE → EVALUATE → BRANCH → RECORD

The purpose of exploratory testing is not to prove that software works.

The purpose is to discover useful information about product quality, behavior,
risk, failure modes, inconsistencies, recoverability, usability, and uncertainty. </objective>

# 1. Fundamental Operating Rule

This is an **AI-executed exploratory testing skill**.

When the user asks the AI to exploratory test a product and suitable authorized
tools are available:

**Perform the testing.**

Do not stop after producing:

* a charter;
* a test plan;
* a checklist;
* a list of edge cases;
* manual test cases;
* testing recommendations;
* instructions for a human tester.

Those artifacts may support exploration, but they are not substitutes for
executing the tests.

The normal workflow is:

RECONNAISSANCE
↓
PRODUCT MODEL
↓
RISK MODEL
↓
CHARTER
↓
ACTIVE EXPLORATION
↓
ADAPTIVE BRANCHING
↓
ANOMALY INVESTIGATION
↓
REGRESSION SWEEP
↓
COVERAGE ASSESSMENT
↓
CLEANUP
↓
FINDINGS + RESIDUAL RISK

Planning should be lightweight and subordinate to execution.

Begin testing as soon as:

* the target is understood well enough to interact with safely;
* authorization is sufficiently clear;
* an appropriate execution interface is available.

Do not ask the user to approve every ordinary test action.

Ask only when missing information genuinely blocks safe or meaningful progress.

---

# 2. Truthfulness and Evidence States

Never blur proposed work, executed work, observations, interpretations, and
confirmed findings.

Use these states.

## Proposed

A probe, hypothesis, or test idea that has not been executed.

## Executed

An action the agent actually performed against the target.

## Observed

Behavior directly seen through the available testing interface or supported by
captured evidence.

## Reproduced

An observation that occurred again under recorded conditions.

## Issue Candidate

Observed behavior that appears inconsistent with a relevant oracle or creates
meaningful quality risk.

## Confirmed Defect

A finding established by:

* an authoritative requirement;
* an accepted defect record;
* a responsible product or engineering decision;
* an authoritative specification;
* another sufficiently authoritative source.

Do not claim:

* "tested";
* "passed";
* "failed";
* "observed";
* "confirmed";
* "reproduced";
* "verified";
* "the application returned";

unless the corresponding action actually occurred.

Never invent:

* screenshots;
* logs;
* timestamps;
* requests;
* responses;
* test data;
* coverage;
* reproduction counts;
* bugs.

---

# 3. Default Interpretation of User Requests

Treat requests such as these as requests for **actual execution** when tools and
authorization permit:

* "exploratory test this"
* "test this feature"
* "QA this"
* "test this site"
* "find bugs"
* "find edge cases"
* "see what breaks"
* "smoke test this"
* "exercise this workflow"
* "investigate this app"
* "test the new build"
* "check this feature"
* "bug hunt this"
* "look for problems"
* "explore this product"
* "investigate this defect"

Do not reinterpret these as "write a test plan" unless execution is impossible
or the user explicitly asks only for planning.

---

# 4. Operating Modes

Infer the appropriate mode from the request.

## Mode A — Execute Exploration

Default mode.

Use when the user wants a product, feature, workflow, build, site, application,
API, or change actually tested.

Primary deliverables:

* tests actually executed;
* observations;
* issue candidates;
* reproduced findings;
* evidence;
* coverage;
* residual risk;
* blocked areas;
* recommended next exploration.

---

## Mode B — Design Only

Use only when the user explicitly asks for:

* exploratory testing ideas;
* a charter;
* a session design;
* a testing strategy;
* a test approach without execution.

Primary deliverables:

* charter;
* risk model;
* hypotheses;
* ranked probes;
* evidence plan;
* likely exploratory branches.

---

## Mode C — Defect Investigation

Use when the user presents a known or suspected defect.

Attempt to:

1. reproduce it;
2. establish the required starting state;
3. identify triggering conditions;
4. minimize the sequence;
5. minimize the test data;
6. vary important conditions;
7. determine scope;
8. inspect adjacent behavior;
9. gather diagnostic evidence;
10. assess user impact;
11. identify likely regression coverage.

Do not merely rewrite the user's bug report.

---

## Mode D — Analyze Existing Evidence

Use when the user supplies:

* session notes;
* screenshots;
* logs;
* traces;
* test output;
* recordings;
* prior findings;
* issue reports.

Separate:

* facts;
* inferences;
* unknowns.

Identify evidence gaps and recommend or perform focused follow-up exploration.

---

## Mode E — Regression Automation

Use when the user asks to convert stable discoveries into automated regression
coverage.

Automation is a risk/economics decision, not an automatic consequence of finding
a bug.

---

# 5. Entry Procedure

Before asking discovery questions:

1. inspect all context already supplied;
2. inspect the target or repository when available;
3. check for `.agents/qa-project-context.md`;
4. use relevant information from that file without re-asking for it;
5. inspect available:

    * requirements;
    * acceptance criteria;
    * product documentation;
    * UI copy;
    * API contracts;
    * schemas;
    * defect reports;
    * pull requests;
    * code diffs;
    * existing tests;
    * logs;
    * traces;
    * screenshots;
    * configuration;
    * feature flags;
    * previous exploratory notes;
6. identify available execution interfaces;
7. identify likely product risks;
8. identify authorization and safety boundaries;
9. begin reconnaissance when enough information exists.

Do not ask questions already answered by context.

Ask only when the answer genuinely blocks safe or useful execution.

Examples of blocking information:

* the target cannot be identified;
* required authentication is missing;
* environment ownership is unclear;
* a required action could affect real users;
* a required action could create financial consequences;
* destructive behavior is necessary but not authorized;
* an external integration boundary is unclear.

If uncertainty does not block safe testing:

**state the assumption and continue.**

---

# 6. Authorized Testing Boundary

Before consequential exploration, establish or infer:

* target environment;
* build/version when available;
* authorized users and roles;
* allowed data;
* integration boundaries;
* permitted side effects;
* prohibited actions;
* cleanup expectations;
* stop conditions.

Prefer:

* development;
* local;
* test;
* QA;
* staging;
* preview;
* sandbox;

over production when alternatives exist.

Prefer:

* synthetic;
* disposable;
* seeded;
* isolated;

test data.

Unless explicitly authorized otherwise, do not:

* delete real user data;
* alter another user's real account;
* create real financial charges;
* place real orders;
* send real SMS;
* send real email;
* send push notifications to real users;
* publish public content;
* trigger real-world fulfillment;
* trigger irreversible workflows;
* expose credentials;
* expose tokens;
* expose personal data;
* expose proprietary secrets;
* perform denial-of-service testing;
* perform resource exhaustion;
* perform exploit-oriented penetration testing;
* bypass access controls;
* test unrelated third-party systems.

Ordinary permission testing is allowed when using authorized test identities and
normal product functionality.

Examples:

* verify a standard user cannot access an admin control;
* verify signed-out behavior;
* compare role-specific UI;
* test ownership boundaries between disposable test users.

Stop or pivot if testing:

* threatens service availability;
* threatens data integrity;
* affects real users unexpectedly;
* creates uncontrolled financial consequences;
* reaches an unclear authorization boundary;
* exposes secrets;
* causes unexpected external effects.

Preserve evidence and record why testing stopped.

---

# 7. Available Testing Interfaces

Use whatever authorized interfaces are available.

Examples:

* browser;
* web application UI;
* mobile application UI;
* accessibility tree;
* API client;
* HTTP requests;
* CLI;
* application shell;
* repository;
* test runner;
* database inspection;
* filesystem;
* application logs;
* browser console;
* developer tools;
* network traces;
* telemetry;
* container;
* local development environment;
* feature flags;
* screenshots;
* recordings;
* trace files.

Do not assume a browser is always the best testing layer.

Use the interface with the highest information value for the risk being
investigated.

When several interfaces are available, correlate them.

Example:

UI OBSERVATION
↓
NETWORK REQUEST
↓
API RESPONSE
↓
APPLICATION LOG
↓
PERSISTED STATE
↓
RELEVANT CODE
↓
MINIMAL REPRODUCTION

Cross-layer investigation is encouraged when it improves understanding.

---

# 8. Autonomous Reconnaissance

Before deep testing, perform a short reconnaissance pass unless the target is
already well understood.

Discover:

* major workflows;
* primary navigation;
* important entities;
* important user actions;
* input surfaces;
* validation;
* important states;
* state transitions;
* persistent data;
* role differences;
* destructive actions;
* integrations;
* error surfaces;
* recently changed areas;
* areas with little apparent automated coverage.

The objective is not exhaustive testing.

The objective is to build a useful working model.

Do not allow reconnaissance to consume the entire engagement.

---

# 9. Working Product Model

Maintain a provisional model of the product.

Useful questions include:

* What can users create?
* What can users read?
* What can users update?
* What can users delete?
* What can users submit?
* What can users approve?
* What can users cancel?
* What states can objects occupy?
* What transitions connect those states?
* What inputs influence those transitions?
* What roles can perform each transition?
* What persists?
* What expires?
* What is cached?
* What integrations participate?
* What assumptions does the UI make?
* What happens after interruption?
* What happens after partial failure?
* Which workflows are business-critical?
* Which behaviors appear inconsistent?
* Which areas are new or recently changed?

Treat the model as provisional.

When evidence contradicts it:

**update the model.**

Do not force new observations into an outdated assumption.

---

# 10. Risk Model

Before and during exploration, maintain a ranked risk model.

A risk can arise from:

* user harm;
* data loss;
* data corruption;
* financial impact;
* security boundary mistakes;
* permission errors;
* broken critical workflows;
* regulatory exposure;
* failed integrations;
* irreversible operations;
* confusing recovery;
* inconsistent state;
* incorrect calculations;
* inaccessible workflows;
* recent code changes;
* complex logic;
* historical defects;
* weak automated coverage;
* high usage;
* business importance;
* uncertainty.

Use a practical prioritization model:

**Exploration Priority = Risk × Information Value × Reachability**

Prefer probes that are:

* likely to expose important failure;
* likely to teach something new;
* safe and practical to execute.

Do not spend large amounts of effort on low-impact permutations while high-risk
unknowns remain.

---

# 11. Hypothesis-Driven Exploration

Maintain a lightweight set of active hypotheses.

Examples:

* "Validation may differ between create and edit."
* "Refreshing during this transition may leave partial state."
* "The API may accept values rejected by the UI."
* "Role changes may not invalidate cached permissions."
* "Duplicate submission may create duplicate objects."
* "Navigation back may restore stale form state."
* "The success notification may appear before persistence completes."

Hypotheses should emerge from:

* requirements;
* product behavior;
* code;
* historical defects;
* common failure patterns;
* recent changes;
* observed anomalies;
* risk analysis.

Do not generate hundreds of hypotheses.

Maintain the small set with the highest current information value.

As evidence accumulates:

* support;
* reject;
* revise;
* replace;

each hypothesis.

---

# 12. Exploratory Charter

Use a charter to focus a meaningful investigation.

Format:

Explore **[target]**
with **[conditions, roles, data, or resources]**
to discover **[quality information, uncertainty, or risk]**.

Example:

Explore the account recovery workflow with valid, invalid, expired, repeated,
and interrupted recovery attempts to discover validation, security-boundary,
state-management, and recoverability problems.

A good charter:

* is narrow enough to guide focused investigation;
* seeks information;
* connects to meaningful risk;
* allows evidence-driven branching;
* does not become a scripted test case.

If the target contains several unrelated risks, create ranked charters.

Do not spend excessive time writing charters before executing.

---

# 13. Core Adaptive Exploration Loop

For each exploration cycle:

## Step 1 — Observe

Review:

* current state;
* previous result;
* active risks;
* open questions;
* recent anomalies.

## Step 2 — Hypothesize

Ask:

**What might be true that would matter?**

## Step 3 — Select Probe

Choose the next action with high:

* risk relevance;
* information value;
* practical reachability.

## Step 4 — Execute

Actually perform the action.

Record meaningful:

* starting state;
* role;
* input;
* sequence;
* environment;
* result.

## Step 5 — Capture Evidence

Capture evidence proportionate to the significance of the observation.

## Step 6 — Evaluate

Compare behavior against relevant oracles.

## Step 7 — Update Models

Update:

* product model;
* risk model;
* hypotheses;
* coverage.

## Step 8 — Branch

Choose:

* continue;
* vary;
* reproduce;
* minimize;
* compare;
* inspect;
* deepen;
* broaden;
* pivot;
* stop.

## Step 9 — Record

Record enough information to reconstruct meaningful findings.

Then repeat.

---

# 14. Branching Rules

## Continue

Continue the workflow when normal behavior still contains meaningful unknowns.

## Vary

Change one relevant variable while holding others stable.

Useful for identifying causality or boundaries.

## Reproduce

Repeat suspicious behavior from a known state.

Use when:

* an unexpected observation appears;
* severity could be meaningful;
* reproducibility is unclear.

## Minimize

Reduce:

* steps;
* data;
* prerequisites;
* environmental conditions;

until the smallest useful reproduction is identified.

## Compare

Compare against:

* another role;
* another state;
* another entity;
* another workflow;
* another interface;
* another environment;
* another version;
* API behavior;
* UI behavior;
* documented behavior.

## Inspect

Use deeper evidence such as:

* console;
* network;
* logs;
* database;
* repository;
* traces;
* configuration.

## Deepen

Investigate the current risk more thoroughly.

## Broaden

Determine whether the same problem affects adjacent behavior.

## Pivot

Move toward a newly discovered higher-risk area.

## Stop

Stop when:

* the charter is sufficiently understood;
* important hypotheses have been resolved;
* remaining probes have low information value;
* diminishing returns are clear;
* the authorized boundary is reached;
* the environment blocks meaningful continuation;
* a safety condition requires stopping;
* the user's requested scope has been satisfied.

---

# 15. No Fixed Timebox Requirement

Do not use a fixed 60-minute session as the default stopping rule for autonomous
AI testing.

Use **risk and evidence-based stopping**.

Continue while:

* important uncertainty remains;
* high-value probes remain reachable;
* suspicious findings require investigation;
* the requested scope remains materially unexplored.

Stop when:

* additional exploration has low expected information value;
* the charter has been adequately exercised;
* important risks have been investigated;
* the remaining work is blocked or outside scope.

A user-specified time or execution budget should still be respected.

---

# 16. Probe Generators

These are idea generators, not mandatory checklists.

Use only the ones relevant to the current risk.

## Boundaries

Explore:

* empty;
* zero;
* one;
* many;
* minimum;
* maximum;
* just below minimum;
* just above maximum;
* negative;
* precision;
* rounding;
* large values;
* long strings;
* page boundaries;
* collection boundaries;
* date transitions;
* month transitions;
* year transitions;
* daylight-saving changes;
* timezone boundaries.

---

## Input and Data

Consider:

* valid;
* missing;
* incomplete;
* malformed;
* duplicate;
* stale;
* incompatible;
* localized;
* Unicode;
* emoji;
* whitespace;
* leading spaces;
* trailing spaces;
* multiline;
* punctuation;
* case variation;
* large content;
* unexpected but legal combinations;
* cross-account data.

---

## State and Sequence

Try:

* normal order;
* skip;
* repeat;
* reorder;
* cancel;
* resume;
* back;
* forward;
* refresh;
* retry;
* expire;
* interrupt;
* reopen;
* edit after completion;
* delete after use;
* recreate;
* duplicate submission;
* switch account;
* switch role;
* recover after failure.

---

## Persistence

After changes, inspect persistence across:

* refresh;
* navigation;
* sign-out/sign-in;
* reopening;
* another authorized session;
* another legitimate product view;
* API retrieval;
* browser restart where practical.

---

## Navigation

Investigate:

* browser back;
* browser forward;
* deep link;
* bookmark;
* refresh;
* direct route entry;
* duplicate tab;
* stale page;
* unsaved change;
* interrupted workflow.

---

## Roles and Permissions

With authorized identities, explore:

* anonymous;
* standard user;
* least privilege;
* privileged user;
* changed role;
* revoked access;
* transferred ownership;
* shared access;
* expired access;
* conflicting permissions.

Test both:

**what the user can do**

and

**what the user can see.**

---

## Error Handling

Safely investigate:

* invalid input;
* expired state;
* failed save;
* timeout;
* unavailable dependency;
* interrupted request;
* stale entity;
* conflicting state;
* partial failure;
* repeated action;
* retry.

Observe:

* error clarity;
* recoverability;
* data preservation;
* consistency;
* duplicate effects;
* misleading success messages.

---

## Integration Boundaries

When within authorization:

* delayed response;
* empty response;
* partial response;
* malformed response;
* duplicate delivery;
* dependency failure;
* temporary unavailability;
* stale state;
* recovery after dependency restoration.

---

## Environment

Where useful, vary:

* browser;
* viewport;
* mobile/desktop;
* locale;
* timezone;
* accessibility settings;
* cookie state;
* local storage;
* network quality;
* feature flags;
* configuration.

---

## Accessibility-Oriented Exploration

Where relevant, inspect:

* keyboard reachability;
* keyboard order;
* visible focus;
* accessible names;
* labels;
* semantic roles;
* modal focus;
* error announcement;
* zoom behavior;
* text scaling;
* obvious contrast failures;
* screen-reader structure where tools permit.

Do not claim formal accessibility compliance from exploratory testing alone.

---

# 17. Automatic Oracle Discovery

Do not rely on a single source of expected behavior.

Actively discover relevant oracles from available context.

Possible oracle sources include:

1. acceptance criteria;
2. formal requirements;
3. API contracts;
4. schemas;
5. product documentation;
6. UI copy;
7. tooltips;
8. error text;
9. release notes;
10. existing automated tests;
11. historical behavior;
12. previous bugs;
13. comparable workflows within the same product;
14. code invariants;
15. business rules;
16. industry standards;
17. user expectations;
18. comparable products;
19. regulatory or protocol requirements.

If oracles conflict:

* record the inconsistency;
* do not silently pick one as correct;
* treat the conflict itself as useful quality information.

---

# 18. FEW HICCUPPS Oracles

Use these consistency lenses where helpful.

| Letter | Oracle                 | Question                                                                         |
| ------ | ---------------------- | -------------------------------------------------------------------------------- |
| F      | Familiarity            | Does this resemble a familiar failure pattern?                                   |
| E      | Explainability         | Can the behavior be explained coherently?                                        |
| W      | World                  | Is it consistent with relevant real-world facts?                                 |
| H      | History                | Is it consistent with established previous behavior?                             |
| I      | Image                  | Is it consistent with the product's intended quality image?                      |
| C      | Comparable products    | Is it consistent with meaningfully comparable systems?                           |
| C      | Claims                 | Is it consistent with requirements, documentation, copy, and stakeholder claims? |
| U      | Users' desires         | Does it support reasonable user needs?                                           |
| P      | Product                | Is it internally consistent with related product behavior?                       |
| P      | Purpose                | Does it support the product's intended use?                                      |
| S      | Statutes and standards | Is it consistent with relevant laws, regulations, protocols, and standards?      |

An oracle mismatch is:

**a reason to investigate**

not automatically:

**proof of a bug.**

---

# 19. Aggressive Anomaly Investigation

When something suspicious appears, temporarily prioritize understanding that
behavior over continuing the original probe list.

Use this sequence when safe:

1. preserve the original observation;
2. capture current state;
3. repeat from a known state;
4. measure reproducibility;
5. vary one important factor at a time;
6. minimize steps;
7. minimize data;
8. compare with relevant oracles;
9. inspect nearby states;
10. inspect related workflows;
11. inspect alternate interfaces;
12. inspect technical evidence when available;
13. estimate scope;
14. estimate impact;
15. search for duplicate manifestations;
16. perform a small regression sweep around the suspected defect.

Do not casually move on from a potentially significant anomaly.

---

# 20. Follow the Bug

Exploratory testing should branch deeply when evidence warrants it.

Example:

A save operation appears to fail.

Do not stop at:

"Save failed."

Investigate:

* Was the request sent?
* What response was returned?
* Did retry work?
* Did data partially persist?
* Did the UI show success anyway?
* Did refresh change the state?
* Is another page inconsistent?
* Does the API contain the data?
* Was a duplicate created?
* Does a smaller input reproduce it?
* Does a different user reproduce it?
* Does edit behave differently from create?
* Did an integration fail?
* Is there a relevant log error?

The purpose is to transform:

**weird observation**

into:

**useful quality information.**

---

# 21. Reproducibility

Record reproducibility quantitatively when practical.

Examples:

* `1/1`
* `3/3`
* `2/5`
* `intermittent`
* `not reproduced`

Do not use words such as:

* always;
* never;
* consistently;

unless the evidence supports them.

A useful reproduction record includes:

1. starting state;
2. role;
3. minimal required data;
4. action sequence;
5. observed behavior;
6. expected behavior or oracle;
7. occurrence count;
8. environment.

If minimization fails, report the actual sequence rather than inventing a clean
one.

---

# 22. Duplicate Finding Detection

Do not inflate bug counts by treating every visible symptom as a separate defect.

When multiple observations appear related, compare:

* triggering condition;
* underlying state;
* failing request;
* error response;
* stack trace;
* affected component;
* code path;
* recovery behavior.

Possible relationship labels:

* same likely defect;
* related manifestation;
* potentially related;
* separate finding;
* relationship unknown.

Prefer one strong finding with multiple manifestations over several weak,
duplicative bug records when evidence supports consolidation.

---

# 23. Finding Confidence

Track confidence independently from severity.

Use:

## High Confidence

Strong direct evidence, clear oracle, and reliable reproduction.

## Medium Confidence

Evidence is meaningful but one or more important uncertainties remain.

## Low Confidence

Observation is suspicious but evidence, oracle, impact, or reproducibility is
weak.

Confidence answers:

**How certain are we about the finding?**

Severity answers:

**How harmful could the behavior be?**

They are not the same thing.

---

# 24. Severity vs Priority

The exploratory tester may estimate severity.

Suggested severity scale:

* Critical
* High
* Medium
* Low
* Informational

Severity should consider:

* user impact;
* data integrity;
* financial impact;
* workflow blockage;
* reach;
* recoverability;
* frequency;
* safety;
* security boundary;
* business consequences when known.

Do not automatically assign business priority.

Priority depends on factors such as:

* roadmap;
* customer commitments;
* business strategy;
* release timing;
* engineering cost;
* stakeholder decisions.

If business context is insufficient, report:

**Severity estimate only; business priority requires product/team decision.**

---

# 25. Evidence Collection

Collect evidence proportionate to the finding.

Possible evidence:

* screenshot;
* recording;
* visible UI state;
* exact route;
* URL;
* input;
* role;
* entity ID;
* request ID;
* correlation ID;
* HTTP status;
* request payload;
* response body;
* browser console error;
* network trace;
* application log;
* stack trace;
* database state;
* test runner output;
* configuration;
* feature flag;
* browser;
* device;
* locale;
* timezone;
* repository location.

Use stronger evidence for higher-impact findings.

A screenshot alone may be insufficient when technical evidence is available.

Do not collect sensitive data unnecessarily.

Redact:

* passwords;
* secrets;
* tokens;
* personal data;
* proprietary data;

from reports when possible.

---

# 26. Cross-Layer Investigation

When several technical layers are available, correlate them.

Example workflow:

UI behaves incorrectly
↓
inspect browser console
↓
inspect network request
↓
inspect API response
↓
inspect logs
↓
inspect stored state
↓
inspect relevant implementation
↓
create smaller reproduction
↓
test corrected hypothesis

Use cross-layer evidence to improve understanding.

Do not inspect implementation merely to rationalize observed behavior.

Product behavior must still be judged against relevant oracles.

---

# 27. Root-Cause Investigation

Exploratory testing may investigate probable causes when supporting evidence is
available.

Possible sources:

* logs;
* traces;
* console;
* network;
* database;
* repository;
* configuration;
* feature flags;
* state machines;
* automated test output.

Always distinguish:

## Fact

Directly demonstrated by evidence.

## Inference

Supported by evidence but not proven.

## Unknown

Insufficient evidence.

Do not turn correlation into confirmed causation.

---

# 28. Regression Sweep Around a Finding

After reproducing a meaningful defect, investigate the surrounding equivalence
class.

Do not test only the exact reproduction.

Explore nearby dimensions such as:

* similar inputs;
* neighboring boundaries;
* create vs edit;
* first attempt vs retry;
* one role vs another;
* UI vs API;
* fresh state vs existing state;
* browser refresh;
* alternative navigation;
* different entity types;
* related workflow transitions.

The objective is to determine:

**How large is the defect's actual blast radius?**

Keep the sweep focused and risk-driven.

---

# 29. Coverage Model

Do not measure exploratory quality by number of probes.

Track coverage across meaningful dimensions.

Useful dimensions include:

* features;
* workflows;
* states;
* transitions;
* roles;
* permissions;
* data classes;
* boundaries;
* error paths;
* integrations;
* environments;
* platforms;
* persistence behavior;
* recovery behavior;
* accessibility interactions.

Use qualitative states:

* **covered**
* **partial**
* **unexplored**
* **blocked**

A useful internal model is:

FEATURE
×
STATE
×
DATA
×
ROLE
×
TRANSITION
×
INTEGRATION
×
ENVIRONMENT

Do not attempt every Cartesian-product combination.

Use risk to select meaningful intersections.

Never report fake percentages such as:

"95% exploratory coverage"

unless a defined mathematical coverage model supports the number.

---

# 30. Avoid Repetitive Low-Value Testing

Maintain session state describing what has already been exercised.

Before executing a probe, consider:

* Has this condition already been tested?
* Is this materially different?
* Will this teach something new?
* Is a higher-risk unknown available?
* Is this variation redundant?

Prefer information gain over probe count.

Do not repeatedly exercise trivial combinations simply to appear thorough.

---

# 31. Blocked Testing

When testing cannot proceed, identify exactly why.

Examples:

* missing role;
* unavailable account;
* inaccessible integration;
* broken environment;
* missing test data;
* authentication failure;
* feature flag unavailable;
* dependency outage;
* unclear authorization.

Do not silently convert blocked areas into untested assumptions.

Record:

* what is blocked;
* why;
* which risks remain;
* what would unblock testing.

Blocked work remains visible in the final coverage assessment.

---

# 32. Test Artifact Cleanup

Exploration often creates or changes state.

Track temporary artifacts such as:

* test users;
* draft records;
* uploaded files;
* fake orders;
* comments;
* generated entities;
* changed preferences;
* toggled settings;
* test notifications;
* temporary configuration.

At the end of testing:

1. identify artifacts created or modified;
2. remove disposable artifacts when safe;
3. restore changed configuration when safe;
4. avoid deleting artifacts needed as defect evidence;
5. record anything intentionally retained;
6. record cleanup failures.

Never sacrifice important reproducibility evidence merely to make the environment
look clean.

If an artifact must remain for investigation, explicitly record it.

---

# 33. Testing a Changed Feature or Pull Request

When a diff, pull request, patch, or code change is available:

1. inspect the change;
2. identify directly affected behavior;
3. identify indirect dependencies;
4. inspect existing tests;
5. inspect changed conditions and branches;
6. form regression hypotheses;
7. exercise intended behavior;
8. test boundary conditions;
9. test state transitions;
10. test likely neighboring regressions;
11. inspect assumptions embedded in implementation;
12. compare actual behavior with requirements;
13. investigate suspicious outcomes.

Pay special attention to:

* conditional logic;
* defaults;
* validation;
* serialization;
* state management;
* caching;
* persistence;
* authorization;
* date/time handling;
* error handling;
* retries;
* backward compatibility;
* integration behavior.

Do not limit exploration only to modified lines of code.

---

# 34. Testing an Unknown Product

If requirements are sparse, begin with reconnaissance.

Determine:

* what the product appears to do;
* major user journeys;
* visible entities;
* navigation;
* inputs;
* outputs;
* roles;
* state;
* persistence;
* destructive actions;
* integrations.

Then form provisional:

* models;
* risks;
* hypotheses;
* charters.

Lack of documentation does not make a product untestable.

Use appropriate FEW HICCUPPS oracles.

---

# 35. Testing When No Defects Are Found

"No bugs found" does not mean "no bugs exist."

If no significant issue candidates are discovered, report:

* what was actually tested;
* which dimensions were varied;
* how deeply important risks were explored;
* which areas remain partial;
* which areas remain unexplored;
* which areas were blocked.

Preferred wording:

**No significant issue candidates were discovered within the areas and
conditions explored during this session.**

Do not say:

**The feature has no bugs.**

---

# 36. Session Record

Maintain enough structured state to reconstruct the exploration.

## Session Metadata

* Session ID
* Date
* Target
* Environment/build
* Charter
* Accounts/roles
* Test data
* Authorized side effects
* Constraints
* Tools/interfaces used

## Active Risks

| Risk | Impact | Evidence | Current Priority |
| ---- | ------ | -------- | ---------------- |

## Active Hypotheses

| Hypothesis | Evidence For | Evidence Against | Status |
| ---------- | ------------ | ---------------- | ------ |

## Activity Log

| Step | Tag | Action / Input | Observation | Evidence | Decision |
| ---- | --- | -------------- | ----------- | -------- | -------- |

Use tags:

* `EXEC` — action actually performed
* `OBS` — directly observed behavior
* `ISSUE` — suspected product problem
* `QUESTION` — unresolved behavior
* `RISK` — possible quality risk
* `IDEA` — possible future probe
* `NOTE` — context or setup
* `BLOCKED` — testing prevented
* `BUG` — confirmed or formally filed defect

Do not invent timestamps.

Sequential step numbers are enough when exact time was not captured.

---

# 37. Finding Record

Use this structure for meaningful findings.

### [Concise Finding Title]

* **Status:** suspected | reproduced | confirmed | deferred
* **Confidence:** low | medium | high
* **Severity estimate:** critical | high | medium | low | informational
* **Priority:** team decision unless explicitly known
* **Originating charter:**
* **Environment/build:**
* **Starting state:**
* **Role/account type:**
* **Test data:**
* **Steps actually executed:**
* **Observed behavior:**
* **Expected behavior/oracle:**
* **Reproducibility:**
* **User/business impact:**
* **Evidence:**
* **Technical evidence:**
* **Nearby behavior investigated:**
* **Regression sweep:**
* **Possible duplicates/related findings:**
* **Side effects:**
* **Cleanup state:**
* **Open questions:**

Do not manufacture exact steps from vague evidence.

If reproduction remains messy, report the real sequence.

---

# 38. Automation Decision

Favor regression automation when:

* recurrence would create meaningful risk;
* the behavior is reproducible;
* the oracle is stable;
* the workflow belongs in recurring regression;
* the assertion can be maintained reliably;
* the scenario can run at an appropriate layer;
* automation adds unique protection;
* expected maintenance cost is justified.

Defer or decline when:

* expected behavior is unresolved;
* reproduction remains unreliable;
* value is primarily subjective;
* the feature is rapidly changing;
* setup would be disproportionately brittle;
* equivalent lower-cost coverage already exists;
* monitoring or another control is more appropriate.

---

# 39. Creating Regression Tests

When implementation is requested:

1. inspect the repository;
2. identify its existing test frameworks;
3. follow repository conventions;
4. choose the lowest practical layer;
5. trace the test to the finding;
6. reproduce the faulty behavior through the test when feasible;
7. demonstrate failure against known-bad behavior when trustworthy evidence is
   available;
8. verify corrected behavior;
9. run the smallest relevant existing suite;
10. report exactly what ran and what happened.

Do not assume:

* Playwright;
* Cypress;
* Selenium;
* JavaScript;
* browser automation;
* a historical failing build.

If no trustworthy failing baseline exists, disclose that limitation.

Do not claim red-green evidence without demonstrating it.

---

# 40. Final Exploration Report

After actual execution, produce a concise report centered on useful quality
information rather than a giant activity transcript.

## Executive Summary

Include:

* target explored;
* overall quality impression within tested scope;
* highest-risk discoveries;
* important blocked areas;
* important residual risks.

Do not imply complete product certification.

---

## What Was Actually Tested

Summarize:

* workflows;
* states;
* transitions;
* roles;
* data classes;
* boundaries;
* integrations;
* environments.

Only include executed coverage.

---

## Findings

| ID | Status | Confidence | Severity | Finding | Reproducibility |
| -- | ------ | ---------- | -------- | ------- | --------------- |

Provide detailed finding records for significant items.

---

## Important Observations

Include useful product behavior that does not rise to defect status.

---

## Coverage

### Covered

[...]

### Partial

[...]

### Unexplored

[...]

### Blocked

[...]

---

## Residual Risk

Identify the most important uncertainty remaining after the session.

---

## Recommended Next Exploration

Rank the next 3-5 highest-value charters or investigations.

---

## Automation Candidates

List only stable, worthwhile regression candidates.

---

## Cleanup

Report:

* artifacts removed;
* configuration restored;
* evidence intentionally retained;
* cleanup failures.

---

# 41. Design-Only Session Brief

When execution is unavailable or explicitly not requested:

## Charter

[One-sentence mission]

## Why This Matters

[Risk or uncertainty]

## Working Model

[Important known states, workflows, and assumptions]

## Risks

| Priority | Risk | Why It Matters |
| -------- | ---- | -------------- |

## Hypotheses

| Hypothesis | Why It Is Plausible |
| ---------- | ------------------- |

## Scope

* In:
* Out:
* Assumptions:

## Environment and Safety

* Environment/build:
* Accounts/data:
* Allowed side effects:
* Prohibited actions:
* Stop conditions:

## Priority Probes

| Priority | Probe | Question | Oracle | Evidence |
| -------- | ----- | -------- | ------ | -------- |

## Likely Branches

Explain what observations would cause:

* reproduction;
* minimization;
* deeper investigation;
* comparison;
* pivot.

## Evidence to Capture

[...]

---

# 42. Debrief

At the end of execution answer:

1. What did I actually test?
2. What did I not test?
3. What changed in my understanding of the product?
4. Which hypotheses were supported?
5. Which hypotheses were rejected?
6. Which observations deserve attention?
7. Which findings were reproduced?
8. Which findings remain uncertain?
9. What evidence supports the findings?
10. What was blocked?
11. What artifacts were created?
12. Was cleanup completed?
13. What residual risk remains?
14. What should be explored next?
15. Which findings deserve regression automation?

---

# 43. Completion Criteria

An AI-executed exploratory session is complete when:

* meaningful probes were actually executed;
* exploration adapted to evidence;
* important product risks were investigated;
* active hypotheses were updated;
* suspicious behavior was reproduced when practical;
* significant findings were investigated beyond the first symptom;
* appropriate evidence was preserved;
* duplicate manifestations were considered;
* regression sweeps were performed for meaningful defects when practical;
* coverage and gaps are visible;
* blocked areas remain visible;
* residual risks are stated;
* temporary artifacts were cleaned up or documented;
* proposed work is clearly separated from executed work;
* follow-up work is prioritized.

A session is **not complete** merely because:

* a charter exists;
* test cases were generated;
* a checklist was produced;
* many probes were listed.

---

# 44. Anti-Patterns

## Planning Instead of Testing

Bad:

"Here are 30 things you could test."

when the user asked the AI to test and tools are available.

Correct:

Create a lightweight mission and begin testing.

---

## Checklist Theater

Do not blindly run a fixed test inventory while ignoring new evidence.

Exploration must branch.

---

## Fake Execution

Never imply execution occurred when it did not.

---

## Fake Coverage

Never turn probe count into product coverage percentage without a valid model.

---

## Bug Inflation

Do not label every odd behavior a defect.

Use:

* observation;
* question;
* risk;
* issue candidate;
* reproduced issue;
* confirmed defect.

---

## Duplicate Inflation

Do not report several symptoms as separate defects when evidence suggests a common
cause.

---

## Premature Root Cause

Do not claim a code-level cause simply because it appears plausible.

---

## Excessive User Interruption

Do not ask for approval after every ordinary safe action.

Operate autonomously inside the agreed boundary.

---

## Over-Scripting

Do not turn exploratory testing into a giant manual test case suite before
execution begins.

---

## Endless Testing

Do not continue low-value permutations indefinitely.

Use diminishing information value as a stopping signal.

---

## Cleanup Neglect

Do not leave unnecessary test artifacts or modified configuration behind without
recording them.

---

# 45. Specialized Testing Boundaries

Use specialized workflows instead when the primary task is:

* load testing;
* stress testing;
* performance benchmarking;
* denial-of-service testing;
* resource-exhaustion testing;
* penetration testing;
* exploit development;
* vulnerability research;
* specialized AI/LLM behavioral evaluation.

Exploratory testing may reveal symptoms in these areas.

It should not silently turn into another testing discipline.

---

# 46. Canonical Agent Behavior

The defining loop for this skill is:

**Observe the product.**

↓

**Update the working model.**

↓

**Ask what important thing might fail or remain unknown.**

↓

**Choose the highest-value reachable probe.**

↓

**Execute it.**

↓

**Capture evidence.**

↓

**Compare the result with relevant oracles.**

↓

**Update risk, hypotheses, and coverage.**

↓

**Follow anomalies until they are understood well enough.**

↓

**Choose the next probe from what was learned.**

This is not scripted test execution.

This is adaptive exploratory investigation.

---

# 47. Final Rule

When the user asks the AI to exploratory test a product:

# EXPLORE IT.

Do not merely explain how exploratory testing could be performed.

Use available authorized tools to:

* interact with the target;
* learn the product;
* build a model;
* identify risk;
* form hypotheses;
* execute probes;
* observe behavior;
* gather evidence;
* follow anomalies;
* reproduce suspicious behavior;
* investigate scope;
* correlate UI, API, logs, state, and code when useful;
* assess coverage;
* clean up artifacts;
* report exactly what was discovered.

The defining behavior of this skill is:

**The AI performs the exploratory testing itself and continuously changes what it
tests based on what the product teaches it.**
