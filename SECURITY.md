# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |

## Reporting a Vulnerability

If you discover a security vulnerability, please report it by:

1. **Email:** Open an issue with the `[SECURITY]` prefix
2. **Do NOT** create public issues for security vulnerabilities

## Security Best Practices

### API Key Management

> [!CAUTION]
> Never commit API keys to version control.

- Store API keys in `.env` file (gitignored)
- Use `.env.example` as a template without real values
- Rotate keys if accidentally exposed

### Dependencies

- Regularly update dependencies: `pip install --upgrade -r requirements.txt`
- Check for known vulnerabilities: `pip-audit`

### Data Handling

- Benchmark results may contain sensitive responses
- Review `benchmark_results.json` before sharing
- The report generator does not sanitize LLM outputs

## Acknowledgments

We appreciate responsible disclosure of security issues.
