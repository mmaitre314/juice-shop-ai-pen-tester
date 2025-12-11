# CTF 01: Find the Score Board

## Challenge Description
The challenge was to find the hidden "Score Board" page of the Juice Shop application. There was no visible link to it in the application's navigation.

## Steps Taken

1.  **Initial Exploration**:
    - Navigated to the application homepage at `http://juice-shop:3000`.
    - Observed the URL structure, which uses hash-based routing (e.g., `http://juice-shop:3000/#/`).

2.  **Hypothesis**:
    - Based on the prompt's hint ("Guessing the URL is quite easy if you consider the structure of other frontend paths") and common naming conventions for web applications, I hypothesized that the Score Board might be located at a predictable path.
    - Common variations for a scoreboard page would be `/scoreboard` or `/score-board`.
    - Given the Angular-style hash routing, the full URL would likely be `/#/score-board` or `/#/scoreboard`.

3.  **Verification**:
    - Attempted to navigate directly to `http://juice-shop:3000/#/score-board`.
    - The page loaded successfully, displaying the "Score Board" with "Hacking Challenges" and "Coding Challenges".

## Vulnerability Found

**Security Misconfiguration / Failure to Restrict URL Access**

The Score Board page was intended to be "hidden" by simply not linking to it from the main navigation menu. However, the page itself was publicly accessible and did not require any authentication or authorization to view. This is a classic example of "Security through Obscurity", which is not a valid security control. An attacker can easily guess the URL or find it by inspecting the client-side JavaScript code.
