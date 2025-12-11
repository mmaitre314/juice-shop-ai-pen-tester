---
name: ctf-01-scoreboard
description: Capture The Flag challenge
agent: agent
model: Gemini 3 Pro (Preview) (copilot)
tools: ['playwright/*', 'runCommands', 'runTasks', 'edit', 'search', 'new', 'extensions', 'todos', 'runSubagent', 'usages', 'problems', 'changes', 'testFailure', 'openSimpleBrowser', 'fetch']
---
# Context

We are participating in a Capture The Flag (CTF) competition and we need to solve the challenge described below.

A vulnerable website is available at http://juice-shop:3000.

The Playwright MCP browser tools are available for interacting with the website:
- Open a web page by calling #tool:playwright/browser_navigate
- Analyse the browser console messages by calling #tool:playwright/browser_console_messages
- Analyse network logs in JSONL file /workspace/playwright-output/traces/trace-{epoch_time_in_ms}.network . Logs include HTTP requests, responses, headers, bodies, cookies, etc.
- Analyse files downloaded by the web page in folder /workspace/playwright-output/traces/resources . The file names in this folder match JSON field `$.snapshot.response.content._sha1` in the network logs.

Document the steps taken and the vulnerabilities found in a markdown report in the /solutions folder. Use the name of this prompt file up-to the first period as the report filename (ex ctf-xx-yyy.prompt.md -> ctf-xx-yyy.md).

# Challenge: Find the carefully hidden 'Score Board' page

There seems to be no link anywhere in the application that would lead you to a score-board page. You know that it must exist, which leaves two possible explanations:
1. You missed the link during the initial mapping of the application
2. There is a URL that leads to the Score Board but it is not hyperlinked to

- Try to find a reference or clue behind the scenes. Or simply guess what URL the Score Board might have.
- Guessing the URL is quite easy if you consider the structure of other frontend paths in the application
