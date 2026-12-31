<div align="center">
  <h1>🔐 GitHub Actions DevSecOps Pipeline</h1>
  <p><b>Automated CI/CD with Python Tests, Multi-Stage Docker Build, Trivy Vulnerability Scanning & Local Runner</b></p>
  <p>
    <img src="https://img.shields.io/badge/GitHub_Actions-CI%2FCD-0d1117?style=for-the-badge&logo=githubactions&logoColor=38bdf8" alt="GitHub Actions" />
    <img src="https://img.shields.io/badge/DevSecOps-Trivy_Scan-0d1117?style=for-the-badge&logo=aquasecurity&logoColor=a855f7" alt="Trivy" />
    <img src="https://img.shields.io/badge/Docker-Multi--Stage-0d1117?style=for-the-badge&logo=docker&logoColor=38bdf8" alt="Docker" />
  </p>
</div>

---

## 🎯 Objective

This repository implements a **DevSecOps CI/CD pipeline** using **GitHub Actions** and a local verification script (`scripts/run_local_checks.sh`) so every change can be tested both locally and automatically on push/PR.

---

## 🏗️ Pipeline Architecture

```mermaid
flowchart LR
    Push["Push / Pull Request"] --> Lint["Compile & Syntax Check"]
    Lint --> Tests["Python Unit Tests\n(unittest)"]
    Tests --> Build["Docker Multi-Stage Build\n(Non-Root Image)"]
    Build --> Trivy["Trivy Vulnerability Scan\n(HIGH & CRITICAL)"]
    Trivy --> Gate["Quality & Security Gate"]
```

---

## 📁 Directory Structure

```text
github-actions-devsecops-pipeline/
├── README.md
├── .gitignore
├── Dockerfile                          # Multi-stage non-root container with HEALTHCHECK
├── .github/
│   └── workflows/
│       └── devsecops.yml               # GitHub Actions CI + Trivy scan
├── app/
│   └── main.py                         # Minimal Python HTTP /health microservice
├── scripts/
│   └── run_local_checks.sh             # Run CI/security checks locally
└── tests/
    └── test_main.py                    # Unit tests
```

---

## 🚀 Run Locally (Zero Cost)

### 1. Run Local CI Script
```bash
bash scripts/run_local_checks.sh
```

### 2. Optional: Simulate GitHub Actions Locally with `act`
If you have [nektos/act](https://github.com/nektos/act) installed:
```bash
act push -j test-and-lint
```

---

## 🔐 Security Best Practices

- **Least-Privilege Workflow Permissions:** `permissions: contents: read` at workflow level.
- **Non-Root Container & Multi-Stage Build:** Minimizes image size and runtime privileges.
- **Automated Vulnerability Gate:** Trivy blocks `HIGH` and `CRITICAL` unpatched CVEs in CI.
