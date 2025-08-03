# Contributing to Blog Agent

Thank you for your interest in contributing to Blog Agent! This document provides guidelines for contributing to this project.

## Getting Started

1. **Fork the repository**
   - Click the "Fork" button on the GitHub repository page
   - Clone your forked repository locally

2. **Set up your development environment**
   ```bash
   git clone https://github.com/your-username/Blog_Agent.git
   cd Blog_Agent
   pip install -r requirements.txt
   ```

3. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp env.example .env
   # Edit .env with your API keys
   ```

## Development Workflow

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Write your code
   - Add tests if applicable
   - Update documentation

3. **Test your changes**
   ```bash
   python app.py
   # Test the API endpoints
   ```

4. **Commit your changes**
   ```bash
   git add .
   git commit -m "feat: add your feature description"
   ```

5. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Create a Pull Request**
   - Go to your fork on GitHub
   - Click "New Pull Request"
   - Select your feature branch
   - Fill out the PR template

## Code Style Guidelines

### Python
- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions small and focused

### Commit Messages
Use conventional commit format:
- `feat:` for new features
- `fix:` for bug fixes
- `docs:` for documentation changes
- `style:` for formatting changes
- `refactor:` for code refactoring
- `test:` for adding tests
- `chore:` for maintenance tasks

### Example
```bash
git commit -m "feat: add support for multiple blog formats"
git commit -m "fix: resolve NameError in blog_node.py"
git commit -m "docs: update API documentation"
```

## Testing

Before submitting a PR, please ensure:

1. **The application starts without errors**
   ```bash
   python app.py
   ```

2. **API endpoints work correctly**
   ```bash
   curl -X POST "http://localhost:8000/blogs" \
     -H "Content-Type: application/json" \
     -d '{"topic": "Test Topic"}'
   ```

3. **No linting errors**
   ```bash
   # If you have flake8 installed
   flake8 src/ app.py
   ```

## Pull Request Guidelines

1. **Title**: Use a clear, descriptive title
2. **Description**: Explain what the PR does and why
3. **Testing**: Describe how you tested your changes
4. **Screenshots**: Add screenshots if UI changes are involved

## Issues

When creating issues:

1. **Use the issue templates** if available
2. **Provide clear descriptions** of the problem
3. **Include steps to reproduce** if it's a bug
4. **Add labels** to categorize the issue

## Questions?

If you have questions about contributing, feel free to:

1. Open an issue with the "question" label
2. Check existing issues for similar questions
3. Review the project documentation

Thank you for contributing to Blog Agent! 🚀 