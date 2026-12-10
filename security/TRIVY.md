
# Trivy – Vulnerability and Secret Scanning

## 1. What is Trivy?

Trivy is an open-source security scanner used to detect:
- Known vulnerabilities in project dependencies.
- Exposed secrets and credentials.
- Misconfigurations in supported files and infrastructure.
- Vulnerabilities in container images and other artifacts.

## 2. Installation

Installed natively on macOS using Homebrew.

Check the installed version:

```bash
trivy --version
```

## 3. Scan the project

```bash
trivy fs --scanners vuln,secret .
```

- `fs`: scans the filesystem.
- `--scanners vuln,secret`: enables vulnerability and secret scanning.
- `.`: scans the current directory.

## 4. Understanding the results

Our scan reported:
- requirements.txt: 0 vulnerabilities.
- security/gitleaks-demo.txt: 1 detected secret.

The detected GitHub token is intentionally fake and exists only as an educational test fixture.

## 5. Why Trivy matters in DevSecOps

Trivy can be integrated into CI/CD pipelines to detect vulnerable dependencies, exposed credentials, and insecure container images before deployment.

This helps shift security checks earlier in the software delivery lifecycle.

## 6. Useful commands

```bash
trivy --version
trivy fs --scanners vuln,secret .
trivy fs --scanners vuln .
```

## 7. Project learning outcome

Trivy was installed and executed successfully.

The dependency scan reported zero vulnerabilities, while the intentional fake-token fixture triggered a secret detection finding.
