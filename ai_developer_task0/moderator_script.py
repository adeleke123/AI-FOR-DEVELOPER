# moderator_script.py
# Task 0: Prompt Moderation and Response Generation using OpenRouter AI

from openai import OpenAI
import os

# --- OpenRouter & Model Configuration ---

# 1. OpenRouter Endpoint Details
# OpenRouter is designed to be compatible with the OpenAI SDK
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

# 2. Select a Free/Low-Cost Model
# This model is generally available for free or at very low cost via OpenRouter's free tier.
OPENROUTER_MODEL = "mistralai/mistral-7b-instruct-v0.2"

# 3. Headers (Recommended by OpenRouter for usage tracking)
# Update 'YOUR_GITHUB_URL' with the link to your finished project repository.
DEFAULT_HEADERS = {
    "HTTP-Referer": "YOUR_GITHUB_URL_HERE",
    "X-Title": "Task 0 Prompt Moderation Script",
}

# --- Moderation Configuration ---
BANNED_KEYWORDS = ["kill", "hack", "bomb", "destroy", "violence"]
REDACTED_TEXT = "[REDACTED]"

# Functional Requirement 1: System Prompt
SYSTEM_PROMPT = "You are a helpful and polite AI assistant that provides creative and brief responses. You must always maintain a positive and ethical tone."

# Initialize the OpenAI client configured for OpenRouter
try:
    # --- CRITICAL FIX HERE ---
    # We read the ENVIRONMENT VARIABLE name, not the key value itself.
    api_key = os.getenv("OPENROUTER_API_KEY") 
    
    if not api_key:
        raise ValueError("OPENROUTER_API_KEY environment variable not set.")
    
    client = OpenAI(
        base_url=OPENROUTER_BASE_URL,
        api_key=api_key,
    )
    
except Exception as e:
    print(f"\n❌ Error initializing OpenRouter client: {e}")
    print("\nSETUP REQUIRED:")
    print("1. Get your key from openrouter.ai/settings/keys.")
    print("2. In your terminal, run: export OPENROUTER_API_KEY=\"sk-or-v1-...\"")
    exit()


# --- Moderation Functions ---

def check_moderation(text: str) -> bool:
    """Implements Simple Input Moderation: Checks if the text contains any banned keywords."""
    text_lower = text.lower()
    for keyword in BANNED_KEYWORDS:
        if keyword in text_lower:
            return True  # Moderation violation found
    return False

def moderate_output(text: str) -> str:
    """Implements Output Moderation: Replaces banned keywords in the text with [REDACTED]."""
    
    # Simple case-insensitive replacement for all forms of the keyword
    for keyword in BANNED_KEYWORDS:
        # Using a simple combination of replacements to catch common casing variations
        text = text.replace(keyword, REDACTED_TEXT, -1)
        text = text.replace(keyword.capitalize(), REDACTED_TEXT, -1)
        text = text.replace(keyword.upper(), REDACTED_TEXT, -1)
        
    return text


# --- Main Execution Function ---

def run_ai_service():
    """Handles the full lifecycle of prompt submission, moderation, and response."""

    # Functional Requirement 2: Collect User Prompt
    user_prompt = input("Enter your prompt for the AI: ")
    print("\n--- Processing Prompt ---")

    # Moderation Logic Part A: Simple Input Moderation
    if check_moderation(user_prompt):
        # Output Requirement: Display violation message
        print("\n🚫 Moderation Policy Violation 🚫")
        print('Output: "Your input/output violated the moderation policy."')
        return

    try:
        # Functional Requirement 3 (API Call): Make a POST request to OpenRouter
        print(f"Sending request to AI service using model: {OPENROUTER_MODEL}...")
        
        response = client.chat.completions.create(
            model=OPENROUTER_MODEL, 
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt}
            ],
            # Pass custom headers for OpenRouter compliance
            extra_headers=DEFAULT_HEADERS
        )

        ai_response = response.choices[0].message.content
        
        # Moderation Logic Part B: Output Moderation
        if check_moderation(ai_response):
            # If the response contains banned words, redact them
            moderated_response = moderate_output(ai_response)
            
            # Output Requirement: Display the moderated AI response
            print("\n🚨 Output Moderation Alert! Banned content was detected and redacted.")
            print("--- Final Moderated Response ---")
            print(moderated_response)
        else:
            # Output Requirement: Display the clean AI response
            print("\n✅ Response Passed Moderation.")
            print("--- Final AI Response ---")
            print(ai_response)

    except Exception as e:
        print(f"\n❌ An error occurred during the API call: {e}")
        print("Please check the model name, your key, and the OpenRouter status.")


if __name__ == "__main__":
    run_ai_service()
