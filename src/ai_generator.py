"""
Day 011 - AI Config Generator
src/ai_generator.py
"""

import os
import sys
import json
import yaml
import openai
from dotenv import load_dotenv

load_dotenv()

def is_secret_requested(prompt: str) -> bool:
    """Detects if the user is asking to hardcode sensitive information."""
    forbidden_terms = ["password", "secret", "private key", "access token"]
    prompt_lower = prompt.lower()
    return any(term in prompt_lower for term in forbidden_terms)

def generate_config(prompt: str, format_type: str) -> str:
    """Calls OpenAI API to generate a configuration file."""
    if is_secret_requested(prompt):
        return "ERROR: Refusing to generate config with hardcoded secrets."

    key = os.getenv("OPENAI_API_KEY")
    if not key:
        print("Error: OPENAI_API_KEY not set in environment.")
        sys.exit(1)
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        f"You are a DevOps expert. The user needs a {format_type.upper()} configuration file.\n"
        "Rules:\n"
        "1. Output ONLY the raw configuration content. Do not include markdown code blocks or explanations.\n"
        "2. Ensure the output is syntactically valid for the requested format."
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
            temperature=0.1,
            max_tokens=1500
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"ERROR: AI Generation Failed - {e}"

def validate_config(content: str, format_type: str) -> bool:
    """Attempts to parse the output if it's JSON or YAML."""
    if format_type.lower() == "json":
        try:
            json.loads(content)
            return True
        except json.JSONDecodeError:
            return False
    elif format_type.lower() in ("yaml", "yml"):
        try:
            yaml.safe_load(content)
            return True
        except yaml.YAMLError:
            return False
    
    # Can't easily validate generic conf, xml, or ini without specific schemas
    return True
