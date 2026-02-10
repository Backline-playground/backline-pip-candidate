# BKLN Candidate (pip)

Sample project that uses `backline-simple-logger` from JFrog Artifactory with pip package manager.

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
