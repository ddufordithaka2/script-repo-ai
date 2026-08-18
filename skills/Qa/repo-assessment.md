---
name: qa-repository-analysis
description: Analyze a repository and produce a QA-focused project profile covering application identity, languages, frameworks, infrastructure, dependencies, tests, CI/CD, and testing risks. Use when asked to inspect a repository for QA planning, test strategy, onboarding, or automation opportunities.
---

# QA Repository Analysis

## Objective

Inspect the current repository and create an evidence-based QA project profile.

Do not guess. Mark unavailable information as `Unknown` and identify how it could be obtained.

## Analysis workflow

### 1. Application identity

Determine:

- Application name
- Repository name
- Purpose and business function
- Service type: API, web application, worker, library, CLI, or batch job
- Runtime environments
- Deployment model
- Owners, if documented

Check:

- `README*`
- `catalog-info.yaml`
- package/build manifests
- application configuration
- deployment manifests
- documentation directories

### 2. Languages and frameworks

Record each language and its version.

Check common sources:

- Java: `pom.xml`, `build.gradle`, `.java-version`
- Node.js: `package.json`, `.nvmrc`
- Python: `pyproject.toml`, `requirements*.txt`, `.python-version`
- Ruby: `Gemfile`, `.ruby-version`
- Go: `go.mod`
- .NET: `*.csproj`, `global.json`

Also identify:

- Application framework and version
- Testing framework and version
- Build tool and version
- Package manager
- Coverage tool
- Linter and static-analysis tools

### 3. Architecture and interfaces

Identify:

- Modules and services
- HTTP/API endpoints
- Message consumers and producers
- Scheduled or batch processes
- Databases
- Caches
- File storage
- External APIs
- Authentication and authorization
- Important data flows

Use source code and configuration as evidence.

### 4. AWS and cloud services

Search dependencies, imports, configuration, IaC, and deployment files for:

- S3
- SQS
- SNS
- Lambda
- DynamoDB
- RDS
- ECS/EKS
- CloudWatch
- EventBridge
- Secrets Manager
- KMS
- API Gateway
- IAM
- Step Functions

For every detected service, record:

| Service | Purpose | Evidence | Test considerations |
|---|---|---|---|
| SQS | Async registration processing | Dependency and queue classes | Redelivery, ordering, DLQ, visibility timeout |

Distinguish confirmed usage from an installed but unused dependency.

### 5. Existing test inventory

Identify:

- Unit tests
- Integration tests
- Contract tests
- API tests
- E2E tests
- Smoke tests
- Performance tests
- Security tests
- Test fixtures and data
- Mocks, stubs, containers, or emulators

Record:

- Test locations
- Test runners
- Commands
- CI jobs
- Coverage thresholds
- Tests excluded or allowed to fail

Never claim tests pass unless they were executed successfully.

### 6. CI/CD and environments

Inspect:

- GitHub Actions
- GitLab CI
- Jenkinsfiles
- Dockerfiles
- Kubernetes/Helm manifests
- Terraform or CloudFormation

Document:

- Build and test stages
- Deployment environments
- Quality gates
- Vulnerability scanning
- Smoke/post-deployment tests
- Manual approvals
- Tests that do not block deployment

### 7. QA risks and gaps

Highlight:

- Critical paths without tests
- External dependencies without contract tests
- Async flows without retry/redelivery coverage
- Databases without integration tests
- Missing test commands or broken local setup
- Unknown or unmeasured coverage
- Tests excluded from CI
- Failure-ignoring configuration
- Unsupported runtimes or old frameworks
- Configuration and environment drift risks
- Missing observability or synthetic checks

Prioritize findings:

- **P0:** Could cause data loss, security exposure, or complete critical-flow failure
- **P1:** Major workflow or integration failure
- **P2:** Important reliability or maintainability gap
- **P3:** Low-impact improvement

## Required output

Create or update `.agents/qa-project-context.md`:

```markdown
# QA Project Context

## Application

| Attribute | Value | Evidence |
|---|---|---|
| Name | ... | ... |
| Purpose | ... | ... |
| Application type | ... | ... |

## Technology stack

| Category | Technology | Version | Evidence |
|---|---|---:|---|
| Language | ... | ... | ... |
| Framework | ... | ... | ... |

## Cloud and infrastructure

| Service | Purpose | Evidence | QA implications |
|---|---|---|---|

## External dependencies

| Dependency | Usage | Failure impact | Existing coverage |
|---|---|---|---|

## Test inventory

| Test type | Framework | Location | CI execution | Gaps |
|---|---|---|---|---|

## Commands

| Purpose | Command |
|---|---|
| Unit tests | ... |
| Integration tests | ... |
| Coverage | ... |

## QA gaps

| Priority | Area | Gap | Recommended action |
|---|---|---|---|

## Unknowns

- ...
```

## Verification

Before completing:

1. Confirm every reported version has a file reference.
2. Confirm every cloud service has dependency, import, configuration, or infrastructure evidence.
3. Distinguish configured tests from executed tests.
4. Confirm test commands come from repository configuration.
5. Run the smallest applicable test command when tooling is available.
6. Ensure the output file is tracked or clearly report that it remains untracked.

## Done when

- Application identity and purpose are documented.
- Languages, frameworks, and versions are documented with evidence.
- Cloud services and external dependencies are mapped.
- Existing tests and CI execution are inventoried.
- QA gaps are prioritized with actionable recommendations.
- Unknown information is explicitly identified.