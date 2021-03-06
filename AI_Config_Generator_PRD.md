# Product Requirements Document (PRD)

**Project Title:** Day 011 - AI Config Generator
**Category:** Python - AI-Assisted OS & File Automation
**Target Audience:** DevOps, Backend Developers, Sysadmins.

## 1. Executive Summary & Objective
The "AI Config Generator" simplifies the complex task of writing infrastructure or application configurations (e.g., Docker-Compose, Nginx, Kubernetes manifests, Apache configs). Instead of looking up exact syntax, the user provides a natural language prompt (e.g., "I need an Nginx config that reverse proxies port 80 to 3000 and adds SSL"), and the LLM returns the syntactically correct config file.

## 2. Core Features & Capabilities
- **Format Agnostic:** Can generate `.yaml`, `.json`, `.conf`, `.ini`, or `.xml` based on the user's explicit request.
- **Syntax Validation:** (Optional/Stretch) Attempts to validate the generated JSON or YAML using Python's built-in libraries before saving.
- **Direct Save:** Allows saving the generated output directly to a file via a `--output <path>` flag.
- **Interactive Prompts:** Uses an interactive CLI wizard to ask clarifying questions if the initial prompt is too vague.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Interactive CLI loop (uses `prompt_toolkit` or `inquirer`).
- **Argument Parsing:** `argparse`.
- **Dependencies:** `python-dotenv`, `openai`, `PyYAML`, `inquirer`.

### 3.1 Required Directory Structure
```text
Day_011_AI_Config_Generator/
├── Day_011_AI_Config_Generator_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── config_wizard.py
│   └── ai_generator.py
└── tests/
    ├── __init__.py
    └── test_validation.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "DevOps Utility" style. Includes examples of generated configs.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup of AI Config Generator repo`.
  - **Commit 2:** Message: `Add interactive inquirer CLI`.
  - **Commit 3:** Message: `Integrate LLM generation and basic PyYAML validation`.

## 5. Security & Edge Cases
- **Secret Halting:** The script should refuse to generate configs if the user asks to hardcode passwords in the prompt.
- **Destructive Overwrites:** Warn the user if the `--output` path points to an existing file, and require a `--force` flag to overwrite.
