# Contributing

Thank you for helping. This project is early, and its rules are strict on purpose: it must stay safe to publish, honest about what is finished, and clear about who deserves credit for what.

## Before you start

Read the [README](README.md), especially the status table. Do not add code, specifications, or mathematical claims without agreement from the maintainers. Technical specifications and the license need Fleet Admiral approval before publication.

## Pull requests and review

- Open a pull request. Direct pushes to `main` are not accepted.
- At least **one approving review** is required before merge.
- Fill out the [pull request template](.github/pull_request_template.md).
- Automated checks (Gitleaks and the pattern scan) must pass. Do not weaken them to make a change pass. Fix the content instead.

## The five security gates

Complete all five before every commit that will become public.

1. **Secret scan.** Run a secret scan (for example `gitleaks detect`) and resolve every finding.
2. **Inspect for sensitive information.** Read documentation, scripts, screenshots, and logs for credentials, personal data, or private details.
3. **Use placeholders.** Replace environment-specific values (addresses, hostnames, paths, account names) with generic placeholders such as `<HOST_ADDRESS>` or `<API_KEY>`.
4. **No private history or proprietary material.** Do not import private repository history, unrelated private research, or proprietary models. Copy only what has been approved, and never copy history wholesale.
5. **Redistribution authorization.** Confirm every file is authorized for public release, including third-party text, data, and code.

## Writing for people

All documentation should be understandable by a developer who is not a mathematician:

- Define technical terms the first time you use them.
- Include a small, practical example where it helps.
- Say plainly what is finished and what is not.
- Prefer short sentences and concrete wording over jargon.

## Attribution rules

Every mathematical or technical idea must be filed under exactly one of three labels:

1. **Established mathematics.** Known results and methods. Credit the historical or scholarly source (for example, the original author and a reliable reference). Never present established work as new.
2. **Third-party contribution.** Work by other people or projects. Give the source, the author, and the license. Do not include it if its license does not permit redistribution.
3. **Original project contribution.** Only when there is evidence: a precise statement of what is new, how it differs from existing work, and a review that supports the claim. Words such as "novel", "first", or "invented" need that evidence and Fleet Admiral approval.

Do not claim patent protection or priority over anyone else's work.

## Implementation status

Label work honestly as one of: **implemented and tested**, **partially implemented**, or **research only**. Never describe unfinished integration, including the Piṅgala-based Hermes plugin research, as completed functionality.

## What not to contribute

- Credentials, passwords, API keys, tokens, or certificates.
- IP addresses (except documentation ranges), MAC addresses, tunnel URLs, or device serial numbers.
- Personal account information, real network configurations, or file paths containing personal information.
- Proprietary financial models, unrelated private research, or material copied from private repositories.
- Unsupported claims of originality, patent protection, or completed functionality.

## Local checks

```sh
gitleaks detect --config .gitleaks.toml
python3 .github/scripts/scan_sensitive.py
```

Optionally, run `pre-commit install` so both checks run before each commit.
