"""
Day 011 - AI Config Generator
src/config_wizard.py

CLI entry point using argparse and inquirer.
"""

import os
import sys
import argparse
from pathlib import Path

import inquirer
from .ai_generator import generate_config, validate_config

def main():
    parser = argparse.ArgumentParser(description="AI Config Generator - DevOps Utility.")
    parser.add_argument("--output", type=Path, help="Path to save the generated config.")
    parser.add_argument("--force", action="store_true", help="Overwrite the output file if it exists.")
    args = parser.parse_args()

    print("🤖 Welcome to the AI Config Generator!")
    
    questions = [
        inquirer.List(
            'format',
            message="What format do you need?",
            choices=['YAML', 'JSON', 'INI', 'XML', 'CONF'],
        ),
        inquirer.Text(
            'prompt',
            message="Describe the configuration you need (e.g. 'Nginx reverse proxy to port 3000')",
            validate=lambda _, x: len(x.strip()) > 5
        )
    ]
    
    answers = inquirer.prompt(questions)
    if not answers:
        print("Canceled.")
        sys.exit(0)
        
    format_type = answers['format'].lower()
    prompt = answers['prompt'].strip()
    
    print("\n⏳ Generating configuration... Please wait.")
    config_content = generate_config(prompt, format_type)
    
    if config_content.startswith("ERROR:"):
        print(f"\n❌ {config_content}")
        sys.exit(1)
        
    print(f"\n✅ Generation complete. Validating syntax for {format_type.upper()}...")
    is_valid = validate_config(config_content, format_type)
    
    if not is_valid:
        print("⚠️ Warning: The generated configuration failed syntax validation. It might contain errors.")
    else:
        print("✅ Syntax looks good!")
        
    print("\n" + "="*40)
    print(config_content)
    print("="*40 + "\n")
    
    if args.output:
        target = args.output.resolve()
        if target.exists() and not args.force:
            print(f"❌ Output file '{target}' already exists. Use --force to overwrite.")
            sys.exit(1)
            
        try:
            # Ensure parent directories exist
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(config_content, encoding="utf-8")
            print(f"🎉 Config saved to: {target}")
        except OSError as e:
            print(f"❌ Failed to write to {target}: {e}")
            sys.exit(1)

if __name__ == "__main__":
    main()
