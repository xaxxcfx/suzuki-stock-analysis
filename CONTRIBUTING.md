# Contributing to Suzuki Stock Analysis

Thank you for your interest in contributing to this project!

## How to Contribute

### Reporting Issues

If you find a bug or have a suggestion:

1. Check if the issue already exists in the issue tracker
2. If not, create a new issue with:
   - A clear title and description
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - Your environment details (OS, Python version)

### Submitting Changes

1. Fork the repository
2. Create a new branch for your feature or fix:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. Make your changes
4. Write or update tests if necessary
5. Ensure your code follows the existing style
6. Commit your changes with a clear commit message
7. Push to your fork and submit a pull request

### Code Style

- Follow PEP 8 guidelines
- Use meaningful variable names
- Add docstrings for functions
- Comment complex logic

### Pull Request Process

1. Update the README.md if needed
2. Update the requirements.txt if you add new dependencies
3. Ensure all tests pass
4. Request review from maintainers
5. Address any feedback

## Development Setup

```bash
# Clone your fork
git clone https://github.com/your-username/suzuki-stock-analysis.git
cd suzuki-stock-analysis

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run tests
python -m pytest tests/
```

## Questions?

Feel free to open an issue for any questions or discussions.
