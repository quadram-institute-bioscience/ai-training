---
title: Hello World
---

## Your First LLM Call from Python

This page walks you through the absolute minimum: install a library, set up your
key securely, and send your first prompt.

---

### Step 1: Install the OpenAI Library

Even though we're using OpenRouter, the standard `openai` Python library works
perfectly — OpenRouter mimics the OpenAI API format.

```bash
pip install openai
```

That's it. The same library works for OpenAI, OpenRouter, and many other
compatible providers.

---

### Step 2: Keep Your API Key Safe

Your API key is like a password that controls access to your account and billing.
If it leaks, anyone can use your credits — or worse, rack up charges.

:warning: **Never hard-code your API key in a Python script.** If you commit it to
Git, it's exposed forever (even if you delete it later).

#### The Safe Way — Environment Variables

Set your key as an environment variable so it stays outside your code:

**On macOS / Linux (terminal):**
```bash
export OPENROUTER_API_KEY="sk-or-v1-your-key-here"
```

Add this line to your `~/.zshrc` or `~/.bashrc` to make it permanent.

**Using a `.env` file (recommended for projects):**

Create a file named `.env` in your project folder:
```
OPENROUTER_API_KEY=sk-or-v1-your-key-here
```

Then install `python-dotenv` to load it automatically:
```bash
pip install python-dotenv
```

:bulb: Add `.env` to your `.gitignore` file immediately:
```bash
echo ".env" >> .gitignore
```

---

### Step 3: Hello, World

Create a file called `hello.py`:

```python
import os
from openai import OpenAI

# Load the key from an environment variable
api_key = os.environ.get("OPENROUTER_API_KEY")
if not api_key:
    raise RuntimeError("OPENROUTER_API_KEY not set")

# Point the OpenAI client to OpenRouter
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

# Send a message
response = client.chat.completions.create(
    model="openai/gpt-4.1-nano",   # cheap and fast for testing
    messages=[
        {"role": "user", "content": "Say hello and tell me what model you are."}
    ],
)

# Print the reply
print(response.choices[0].message.content)
```

Run it:
```bash
python hello.py
```

Expected output (exact wording will vary):
```
Hello! I'm GPT-4.1 Nano, a compact version of OpenAI's language model.
I'm running through the OpenRouter API.
```

---

### Step 4: Switching Models

One of the best things about OpenRouter: switch models by changing **one string**.

```python
# Try Claude instead — everything else stays the same
response = client.chat.completions.create(
    model="anthropic/claude-3.5-haiku",   # only this line changed
    messages=[
        {"role": "user", "content": "Say hello and tell me what model you are."}
    ],
)
```

Available models you can try (check [openrouter.ai/models](https://openrouter.ai/models)
for the full, up-to-date list):

| Model string | Provider | Cost (approx.) |
|---|---|---|
| `openai/gpt-4.1-nano` | OpenAI | Very cheap |
| `openai/gpt-4o` | OpenAI | Moderate |
| `anthropic/claude-3.5-haiku` | Anthropic | Cheap |
| `anthropic/claude-sonnet-4-20250514` | Anthropic | Moderate |
| `google/gemini-2.5-flash` | Google | Free tier available |
| `meta-llama/llama-4-maverick` | Meta | Cheap |
| `deepseek/deepseek-chat` | DeepSeek | Very cheap |

:bulb: For testing and development, start with `openai/gpt-4.1-nano` or
`google/gemini-2.5-flash` — they cost fractions of a cent per call.

---

### Using `python-dotenv` (Recommended Approach)

If you installed `python-dotenv`, your script can load the `.env` file automatically,
so you don't need to set environment variables manually:

```python
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # loads .env from the current directory

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)

# ... rest of your code
```

:arrow_right: This is the approach used throughout the rest of this module.

---

### What's Next?

Now that you can send a single prompt, the next page shows you how to build
something genuinely useful: batch-processing images into an HTML gallery with
AI-generated descriptions.
