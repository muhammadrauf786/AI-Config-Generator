# AI Config Generator

Stop looking up config syntax — describe what you need in plain English.

## What it does

- Takes a natural language prompt (e.g. "I need an Nginx config that reverse proxies port 80 to 3000 and adds SSL") and returns a syntactically correct config file
- Works for infrastructure and application configs: Docker-Compose, Nginx, Kubernetes manifests, Apache, and more

## Features

- **Format agnostic:** Generates `.yaml`, `.json`, `.conf`, `.ini`, or `.xml` based on what you ask for
- **Syntax validation:** Attempts to validate generated JSON or YAML with Python's built-in libraries before saving
- **Direct save:** Save the generated output straight to a file with an `--output <path>` flag
- **Interactive prompts:** A CLI wizard asks clarifying questions when the initial prompt is too vague

## Tech Stack

- Python 3.9+
- `argparse` for the command-line interface
- `prompt_toolkit` / `inquirer` for the interactive wizard
- `python-dotenv`, `openai`

## Usage

1. Install dependencies: `pip install -r requirements.txt`
2. Add your OpenAI API key to a `.env` file
3. Run the generator with your request in plain English — the config file is created for you

## License

MIT — see the LICENSE file.
