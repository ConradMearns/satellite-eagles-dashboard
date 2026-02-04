# AGENTS.md

## Dev environment tips

### Working with uv and inline dependencies

This project uses `uv` with inline script dependencies. Each Python script declares its own dependencies in a special comment block at the top of the file.

Example script with inline dependencies:
```python
#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "pandas>=2.0.0",
#     "matplotlib>=3.7.0",
#     "requests>=2.31.0",
# ]
# ///

import pandas as pd
import matplotlib.pyplot as plt
import requests

# Your code here...
```

### Adding dependencies to a script

To add a new dependency to a script:
1. Open the script file
2. Add the package to the `dependencies` list in the header comment block
3. Use the format `"package-name>=version"` for each dependency
4. Save and run - uv will automatically install the new dependency

Example adding `numpy`:
```python
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "pandas>=2.0.0",
#     "numpy>=1.24.0",  # Added numpy
# ]
# ///
```

### Running scripts

Run any script with inline dependencies using:
```bash
uv run script_name.py
```

Or make the script executable and run directly:
```bash
chmod +x script_name.py
./script_name.py
```

### Common uv commands

```bash
# Run a script with inline dependencies
uv run my_script.py

# Run a script with additional arguments
uv run my_script.py --input data.csv --output results.json

# Check uv version
uv --version

# Create a new virtual environment (if needed for project-wide deps)
uv venv

# Add a tool globally
uv tool install ruff

# Run a one-off command with a package
uv run --with httpx python -c "import httpx; print(httpx.get('https://example.com').status_code)"
```

### Project structure

Each script is self-contained with its own dependency declarations. This makes scripts:
- Portable - easy to share and run anywhere with uv installed
- Isolated - different scripts can use different versions of the same package
- Simple - no need for a separate requirements.txt or pyproject.toml

## Testing instructions

Testing setup is not yet configured for this project.

To add testing:
1. Choose a testing framework (pytest recommended)
2. Add test files following the pattern `test_*.py` or `*_test.py`
3. Add pytest to your script dependencies when needed
4. Run tests with `uv run pytest`

Example test script:
```python
#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "pytest>=7.0.0",
# ]
# ///

def test_example():
    assert 1 + 1 == 2
```

## PR instructions

- Keep commit messages clear and descriptive
- Run scripts to verify they work before committing
- Ensure all inline dependencies are properly declared
- Update this AGENTS.md file if you establish new conventions

## Tips for AI agents

- Always check the inline dependencies block at the top of each Python file
- When adding new imports, add the corresponding package to the dependencies list
- Use `uv run` to execute scripts - don't assume packages are globally installed
- Each script is independent - changes to one script's dependencies don't affect others
- If a script errors with `ModuleNotFoundError`, add the missing package to its dependencies block

## META - MAINTAINING THIS DOCUMENT

### Writing Effective Guidelines

When adding new rules to this document, follow these principles:

**Core Principles (Always Apply):**
1. Use absolute directives - Start with "NEVER" or "ALWAYS"
2. Lead with why - Explain the problem before the solution (1-3 bullets max)
3. Be concrete - Include actual commands/code
4. Minimize examples - One clear point per code block
5. Bullets over paragraphs - Keep explanations concise

**Optional Enhancements (Use Strategically):**
- ❌/✅ examples: Only when the antipattern is subtle
- "Warning Signs" section: Only for gradual mistakes
- "General Principle": Only when abstraction is non-obvious

**Anti-Bloat Rules:**
- ❌ Don't add "Warning Signs" to obvious rules
- ❌ Don't show bad examples for trivial mistakes
- ❌ Don't write paragraphs explaining what bullets can convey
