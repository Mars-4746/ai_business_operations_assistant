# AI Business Operations Assistant

A small portfolio prototype demonstrating a human-in-the-loop AI workflow for a service business.

## What it demonstrates

- Customer enquiry classification and urgency triage
- Short summaries of incoming messages
- Drafting customer replies
- Missing-information and risk flagging
- Human review and approval before a response is used
- Downloadable JSON approval record for a simple audit trail

## Important scope and honesty

This is a portfolio prototype, not a production system. It does not send emails, connect to a CRM, monitor inboxes, or run autonomous agents. Demo mode uses deterministic sample logic and does not call an AI model. OpenAI API mode uses an API key supplied by the operator. A ChatGPT subscription does not automatically include API credits.

## Run locally

1. Install Python 3.10 or newer.
2. Download and unzip this project.
3. Open a terminal in the project folder.
4. Create and activate a virtual environment (recommended).
5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Start the app:

   ```bash
   streamlit run app.py
   ```

7. Open the local URL shown in the terminal. Select **Demo mode** to try the workflow without an API key.

## Enable OpenAI API mode

1. Copy `.env.example` to `.env`.
2. Add your own API key to `OPENAI_API_KEY`.
3. Optionally set `OPENAI_MODEL` (default: `gpt-4o-mini`).
4. Restart the app and select **OpenAI API**.

Never upload `.env` or API keys to GitHub. The `.gitignore` file excludes `.env`.

## Features
Review queue (urgent first), approve or reject, blocking checks for unverified prices and promises, dashboard and JSON export. The queue lasts only for the browser session.

## Tests
    python -m unittest
