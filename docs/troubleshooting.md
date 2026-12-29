# Troubleshooting Guide

## Common Issues

| Error Code | Description | Solution |
|------------|-------------|----------|
| 403 | Bot token invalid or missing permissions | Verify token in `.env`, ensure bot has `Send Messages`, `Read Message History`, `Manage Messages` permissions |
| 404 | Command not found | Check command spelling, ensure command file exists in `commands/` directory |
| 500 | Internal server error | Check `logs/` directory for stack trace, restart bot process |
| 429 | Rate limit exceeded | Wait 1-5 minutes, then retry; consider increasing delay between commands |

## Checklist

- [ ] Bot token loaded correctly (no `***` in logs)
- [ ] All required permissions enabled in Discord server settings
- [ ] Configuration file (`.env`) is present and valid
- [ ] Bot process is running (check `processes/` directory)
- [ ] Command files are in correct directory and properly formatted
- [ ] No syntax errors in Python files (use `python -m py_compile *.py`)
