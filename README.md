# 🐍 Vetlog Emailer

**Installation**

1. Clone the repository

```sh
git clone https://github.com/josdem/py-vetlog-emailer
cd py-vetlog-emailer
```

2. Install the dependencies

```sh
uv sync

# To include dev dependencies (e.g., for testing):
uv sync --extra dev
```

3. (Optional) Verify installation

```sh
uv run version
```

## Usage

**Run**

```sh
# Send email
uv run send --to "someone@email.com" --subject "Hello" --body "Hi There"
```

**Test**

```sh
# Test everything
uv run pytest tests/unit -v

# Test a specific file
uv run pytest tests/unit/test_config.py

# Test a matching keyword
uv run pytest -k config
```

**Format**

```sh
# Check code for linting/formatting issues (does not fix)
uv run ruff check

# Format code automatically
uv run ruff format

# Automatically fix linting issues
uv run ruff check --fix
```


**References**
[https://developers.google.com/workspace/gmail/api/quickstart/python](https://developers.google.com/workspace/gmail/api/quickstart/python)

**Notes**
- Be sure to copy your `credentials.json` to the right directory
- Make sure to select `https://www.googleapis.com/auth/gmail.send` in [Data Access Scopes](https://console.cloud.google.com/auth/scopes)