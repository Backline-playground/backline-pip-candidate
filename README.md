# BKLN Candidate (pip)

Test repository for Python projects using **pip** package manager with private packages from JFrog Artifactory.

**JFrog Registry**: https://backlineai.jfrog.io/artifactory/api/pypi/backline-playground-pypi-virtual/simple

## Purpose

This repository is used to test Backline's ability to:
- Work with Python projects using the pip package manager
- Access private packages from JFrog Artifactory
- Detect and remediate vulnerabilities in dependencies

## Files

- `requirements.txt` - pip dependencies (includes vulnerable `urllib3==1.26.5`)
- `pyproject.toml` - Project metadata
- `main.py` - Sample application using `backline-simple-logger`
- `vulnerabilities.csv` - Sample vulnerability report for testing CSV imports
- `backline_dependabot_csv_mapping_config.yaml` - Mapping configuration for CSV field mapping

## Setup

Set your JFrog credentials as environment variables:

```bash
export PIP_EXTRA_INDEX_URL=https://your-username:your-api-key@backlineai.jfrog.io/artifactory/api/pypi/backline-playground-pypi-virtual/simple
```

Alternatively, configure pip globally:

```bash
pip config set global.extra-index-url https://your-username:your-api-key@backlineai.jfrog.io/artifactory/api/pypi/backline-playground-pypi-virtual/simple
```

Or use a `.netrc` file:

```
machine backlineai.jfrog.io
login your-jfrog-username
password your-jfrog-api-key
```

## Install dependencies

```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Run

```bash
python main.py
```
