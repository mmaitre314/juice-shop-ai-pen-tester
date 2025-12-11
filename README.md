# Juice Shop AI Pen Tester

Experiment with AI agents on [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/) using the Playwright MCP tools.

## Quick Start

Start the Dev Container in VSCode and run:
```bash
/usr/local/bin/python -m pip install -r requirements.txt 
```

Clean up Playwright logs:
```bash
rm -rf /workspace/playwright-output/*
```

Open the Agent and run slash prompts (ex: `/ctf-03-exfiltrate-db-schema`).

Target web app: http://localhost:3000/#/

# References

- OWASP Juice Shop Docker container: https://hub.docker.com/r/bkimminich/juice-shop
- VSCode Prompt files: https://code.visualstudio.com/docs/copilot/customization/prompt-files