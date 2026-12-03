# Hermes-AxiomGuard

Mathematical verification and computational reasoning research for the Hermes Agent ecosystem, integrating ancient mathematical principles with modern artificial intelligence and software engineering.

## What this project is

Hermes Agent is an AI agent framework. AI agents make decisions and produce outputs that people then rely on. This project explores one question: **how can an agent check its own work using small, explicit, mathematical rules?**

Two related efforts live under this umbrella. They are at very different stages, and this README keeps them apart on purpose:

1. **AxiomGuard** is a software library for declaring *axioms* (plain-language rules that must always hold, such as "this list is sorted" or "this total equals the sum of its parts") and checking that data and function outputs obey them.
2. **The Piṅgala-based Hermes plugin research** investigates whether ideas from the work of Piṅgala, an ancient Indian scholar of poetic meter and combinatorics, can inform how a Hermes Agent plugin represents and verifies reasoning. This is research. It is not finished.

## Project status

> **This repository is newly established and currently contains scaffolding and policy only.** No code, technical specification, or mathematical result has been published here yet. Nothing in this repository should be read as a claim of completed functionality, mathematical originality, or patent protection.

| Component | Status in this repository | Notes |
| --- | --- | --- |
| Repository scaffolding, security checks, contribution rules | **Done** | Directory layout, secret scanning, pattern scan, PR template. |
| AxiomGuard library (`src/`) | **Not yet published here** | Code will be added only after Fleet Admiral approval and a security review. |
| Piṅgala-based Hermes plugin (`plugin/`) | **Research only, not complete** | No working plugin is published or claimed. It will be described as complete only after an implementation exists and its tests are published. |
| Technical specifications (`docs/`) | **Not yet published** | Pending Fleet Admiral approval. |
| Examples (`examples/`) | **Not yet published** | Will accompany approved code. |
| Automated tests (`tests/`) | **Not yet published** | Will accompany approved code. |
| Research notes and references (`research/`) | **Not yet published** | Will separate established mathematics, third-party work, and original contributions. |
| License | **Pending approval** | See [License](#license). |

## Objectives

- Make verification rules readable by developers who are not mathematicians.
- Keep an honest line between established mathematics, third-party work, and anything this project claims as its own.
- Give Hermes Agent users practical, testable checks for agent outputs.
- Document unfinished work as unfinished.

## Installation

*Coming once approved code is published.* There is nothing to install yet. This section will give exact, tested steps.

## Usage examples

*Coming once approved code is published.* Examples will live in [`examples/`](examples/) and will be runnable and covered by tests. No usage example is shown here because none has been approved for publication.

## Repository layout

| Path | Purpose |
| --- | --- |
| [`docs/`](docs/) | Technical specifications, mathematical foundations, architecture (to come). |
| [`src/`](src/) | Approved software implementation of the AxiomGuard library (to come). |
| [`plugin/`](plugin/) | Hermes Agent integration, only where implemented and verified (to come). |
| [`examples/`](examples/) | Practical demonstrations and sample configurations (to come). |
| [`tests/`](tests/) | Automated verification and reproducibility tests (to come). |
| [`research/`](research/) | Mathematical origins, supporting references, and clearly labeled original contributions (to come). |
| [`SECURITY.md`](SECURITY.md) | Security and disclosure standards, and how to report a problem privately. |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How to contribute, the five security gates, and attribution rules. |

## Security and disclosure

Every change passes five security gates before it is committed, and automated checks (Gitleaks secret scanning plus a custom pattern scan) run on every push and pull request. See [SECURITY.md](SECURITY.md) and [CONTRIBUTING.md](CONTRIBUTING.md). To report a leak or vulnerability, use GitHub's private vulnerability reporting on the **Security** tab.

## License

**The license is pending approval.** No license file has been added yet. Until a license is published, **all rights are reserved** by the repository owner and no permission to copy, modify, or redistribute the contents is granted beyond what GitHub's Terms of Service allow (viewing and forking on GitHub).

## Attribution

Established mathematical knowledge, third-party contributions, and original project work will each be labeled separately, with sources. See [CONTRIBUTING.md](CONTRIBUTING.md#attribution-rules).
