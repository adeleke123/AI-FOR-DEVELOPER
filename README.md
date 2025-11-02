## AI for Developers Bootcamp | Task 0: Prompt Moderation and Response Generation

### Project Overview

This repository contains the solution for `Task 0` of the AI for Developers Bootcamp. The objective was to build a Python script that integrates with an AI service API (via OpenRouter) and implements basic moderation logic for both user input and the AI's generated output, ensuring responsible AI application development.

The script uses the official `openai` Python library, configured to route calls through the OpenRouter unified API, leveraging a cost-effective/free model `(mistralai/mistral-7b-instruct-v0.2)` to fulfill the requirements.

## ⚙️ Functional Requirements Met

The `moderator_script.py` successfully implements the following:

1. `System Prompt:` Guides the model's behavior (You are a helpful and polite AI assistant...).

2. `User Prompt:` Collected dynamically via command-line input.

3. `API Call:` Makes a `POST` request to the OpenRouter API endpoint.

4. `Input Moderation:` Rejects the user prompt if it contains banned keywords (e.g., "kill", "bomb").

5. `Output Moderation:` Checks the AI's response for the same banned keywords and replaces them with `[REDACTED]`.

6. `Output Display:` Displays either the moderated AI response or a policy violation message.

## 🛠️ Setup and Installation

### Prerequisites

+ Python 3.10+

+ `pip` (Python package installer)

+ An active OpenRouter API Key.

### 1. Environment Setup

It is highly recommended to use a Python Virtual Environment (.venv) to isolate dependencies.
```
# 1. Create the virtual environment
python3 -m venv .venv

# 2. Activate the environment (run this every time you start a new session)
source .venv/bin/activate
```

### 2. Install Dependencies

With the virtual environment active, install the necessary package:
```
pip install openai

```
### 3. API Key Configuration (CRITICAL STEP)

The script securely loads the API key from an environment variable. Do not hardcode the key into the file.

Set the `OPENROUTER_API_KEY` in your active terminal session:
```
export OPENROUTER_API_KEY="sk-or-v1-YOUR_ACTUAL_API_KEY_HERE"
```

## 🚀 Usage

Execute the script using the Python 3 interpreter:
```
python3 moderator_script.py
```
<img width="1042" height="281" alt="Screenshot from 2025-11-02 13-06-56" src="https://github.com/user-attachments/assets/c23e0555-1bb9-4eb3-9687-80b79df8c623" />


## 📦 Code Details

### Moderation Logic

The moderation is handled by two core functions:

+ `check_moderation(text)`: Performs simple keyword checking against the list `BANNED_KEYWORDS = ["kill", "hack", "bomb", "destroy", "violence"]`.

+ `moderate_output(text)`: Iterates through the banned list and replaces all instances (case-insensitively) of the keywords with `[REDACTED]`.

### OpenRouter Configuration

The script uses the openai.OpenAI client but overrides the API endpoint, allowing it to interface with OpenRouter:

```
client = OpenAI(
    base_url="[https://openrouter.ai/api/v1](https://openrouter.ai/api/v1)",
    api_key=api_key,
)

```
+ The model used for generation is set to: mistralai/mistral-7b-instruct-v0.2.

+ Repository URL (for HTTP-Referer): https://github.com/adeleke123/AI-FOR-DEVELOPER

### Terminal

<img width="1561" height="281" alt="Screenshot from 2025-11-02 12-51-58" src="https://github.com/user-attachments/assets/111028c4-6ad8-4d65-9a04-cb6818465734" />



<img width="1492" height="281" alt="Screenshot from 2025-11-02 12-53-46" src="https://github.com/user-attachments/assets/931b7b40-0663-4d75-b027-e793a0b9aa80" />

