# Codeprompt

A simple Python utility that helps gather code files into a single formatted output for use with large language models (LLMs). Perfect for when you need to share your codebase context with AI assistants.

## What it does

Codeprompt takes file patterns (like `src/**/*.py` or `*.js`), reads matching files, and combines their contents into a single, well-formatted output that's ready to paste into ChatGPT, Claude, or other AI tools.

## Installation

### Option 1: Install from source (recommended for local development)

```bash
# Clone or download the repository
cd codeprompt

# Install in development mode
pip install -e .
```

After installation, the `codeprompt` command will be available in your terminal from anywhere.

### Option 2: Direct installation with pip

```bash
pip install .
```

## Usage

### Basic usage

```bash
# Gather all Python files in src directory
codeprompt "src/**/*.py"

# Multiple patterns
codeprompt "src/**/*.py" "tests/**/*.py" "*.md"

# Copy result directly to clipboard (macOS)
codeprompt "src/**/*.py" --clipboard

# Save to file
codeprompt "src/**/*.py" --output my_code.txt
```

### Advanced options

```bash
# Ignore certain files or directories
codeprompt "**/*.py" --ignore "*/venv/*" "*.pyc" "__pycache__"

# Limit output size (useful for large codebases)
codeprompt "**/*.py" --max-size 5  # 5MB limit

# Custom code block markers
codeprompt "**/*.py" --start-marker "```python" --end-marker "```"
```

## Command-line options

- `patterns` - One or more glob patterns to match files (required)
- `-i, --ignore` - Patterns to ignore (e.g., `'*.pyc'`, `'*/venv/*'`)
- `-c, --clipboard` - Copy the result to clipboard (macOS only)
- `-o, --output` - Write the result to a file instead of stdout
- `-m, --max-size` - Maximum size in MB for the combined output
- `--start-marker` - Custom start marker for code blocks (default: ` ``` `)
- `--end-marker` - Custom end marker for code blocks (default: ` ``` `)

## Examples

### Gather Python project for AI review
```bash
codeprompt "src/**/*.py" "tests/**/*.py" --ignore "*/migrations/*" --clipboard
```

### Export documentation and config files
```bash
codeprompt "*.md" "*.yml" "*.yaml" "*.json" --output project_docs.txt
```

### Quick JavaScript project export
```bash
codeprompt "src/**/*.{js,jsx,ts,tsx}" --ignore "*/node_modules/*" "*.test.*"
```

## Output format

Each file is formatted like this:

```
File: src/main.py
```python
def hello():
    print("Hello, world!")
```

File: src/utils.py
```python
def add(a, b):
    return a + b
```
```

This format is optimized for AI assistants to understand file structure and content clearly.

## Requirements

- Python 3.9+
- macOS (for clipboard functionality)

## Tips

1. **Start specific**: Use targeted patterns like `src/**/*.py` rather than `**/*` to avoid including unwanted files
2. **Use ignore patterns**: Exclude common directories like `node_modules`, `venv`, `.git` using `--ignore`
3. **Size limits**: Use `--max-size` for large codebases to stay within AI token limits
4. **Clipboard workflow**: Use `--clipboard` to quickly copy and paste into AI tools

## License

MIT License