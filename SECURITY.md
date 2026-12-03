# Security policy

## Reporting a vulnerability or a leak

Please report privately. **Do not open a public issue or pull request that quotes the sensitive material.**

1. Use GitHub's private vulnerability reporting: open the **Security** tab of this repository and choose **Report a vulnerability**, or go to <https://github.com/Starrkiing/Hermes-AxiomGuard/security/advisories/new>.
2. If private reporting is unavailable, contact the repository owner directly, without including the secret in a public comment, subject line, or gist.
3. If the leaked value is a live credential, rotate or revoke it at the source right away.

## Scope

In scope:

- Credentials, tokens, keys, or certificates committed to this repository.
- Personal information, device identifiers, live network addresses, or private filesystem paths committed here.
- Material from private repositories or unrelated private research that was published here by mistake.
- Documentation that misstates implementation status (for example, describing unfinished work as complete).
- Vulnerabilities in code published in this repository, once code is published.

Out of scope:

- Vulnerabilities in third-party software, including Hermes Agent itself. Report those to the maintainers of that software.
- Attacks against systems or accounts you do not own or are not authorized to test.

## Disclosure standards

This repository must never contain:

- Credentials, passwords, API keys, tokens, or authentication certificates.
- IP addresses (other than documentation ranges), MAC addresses, tunnel URLs, or device serial numbers.
- Personal account information, network configurations, or local paths containing personal information.
- Proprietary financial models or unrelated private research.
- Unsupported claims of mathematical originality, patent protection, or completed functionality.

## Automated safeguards

- GitHub secret scanning and push protection are enabled.
- A GitHub Actions workflow runs Gitleaks and a custom pattern scan on every push and pull request.
- Changes to `main` go through a pull request that requires review.

These are a backstop, not a substitute for human review. See [CONTRIBUTING.md](CONTRIBUTING.md) for the five gates that apply before every commit.
