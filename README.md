# Code Explanation Tool

A tiny web app that explains code snippets using an OpenAI model and a simple Gradio UI.

Short overview:
- `index.py`: launches the Gradio interface where you paste code and get a streamed explanation.
- `explainer.py`: wraps calls to the OpenAI client and yields explanation text as it streams.

Requirements:
- Python 3.8+
- Packages: `gradio`, `openai`, `python-dotenv`

Setup:
1. Create a `.env` file in the project root containing your OpenAI key:

```
OPENAI_API_KEY=sk-REPLACE_WITH_YOUR_KEY
```

2. Install dependencies:

```bash
python -m pip install gradio openai python-dotenv
```

Run:

```bash
python index.py
```

The app will open a local Gradio UI. Paste a code snippet and it will display a step-by-step explanation.

Notes:
- If you don't have Python/pip available on Windows, install Python and ensure `python` is on your PATH.
