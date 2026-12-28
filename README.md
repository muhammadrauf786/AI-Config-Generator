# AI Config Generator: Plain English to Config, Honest Limits

A small Python sketch: pick YAML, JSON, INI, XML or CONF, describe the setup in plain English, get raw configuration back, see a syntax verdict, and save with an output flag that refuses overwrite without force. Read the limits before deploying anything it writes.

Write-up with honest limits: https://muhammadrauf.com/ai-config-generator-plain-english/

## Honest scope

- Credit: low temperature, raw-content prompt, real JSON and YAML parsing, a secret-refusal check before the model call, clean cancellation, parent folder creation, and existing-file protection without force.
- The wizard asks two questions only, format and description. No clarifying questions, target version, environment or non-interactive mode exists.
- The secret check is four substrings. Passwordless and environment-placeholder requests are refused, while API key, credentials, bearer token, passwd and hyphenated private-key requests are allowed, all verified. Generated content is never scanned.
- XML, INI and CONF always validate true, verified with broken samples. JSON scalars, empty YAML, plain-sentence YAML and duplicate YAML keys pass, verified. No schema or target-tool check exists.
- The reply is trusted word for word. Fenced output with explanation passes through, an empty reply is saved as an empty file, and truncation is unchecked, verified.
- Invalid YAML is saved after its warning, verified. The existing-file refusal arrives after generation is billed, force overwrites with no backup or diff, and a symlinked output overwrites its target, verified.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Config-Generator.git
cd AI-Config-Generator
pip install -r requirements.txt
python -m src.config_wizard --output nginx.conf
```

Set OPENAI_API_KEY in the environment or a local .env file. Your description is sent to the model provider whole, with no preview or redaction. Read every generated line and run the real tool check, such as an nginx test or a Kubernetes dry run, before deploying.

## Testing

Checked 28 December 2026. All five Python files compile. Behaviour exercised with model, environment and prompt libraries stubbed, invented temporary folders, and the real YAML parser: secret check false positives and negatives, JSON scalar and empty YAML acceptance, duplicate keys, broken XML, INI and CONF declared valid, fenced reply passthrough, empty reply saved, long prompt sent whole, invalid YAML saved after warning, existing-file refusal after a billed call, force and symlink overwrite, cancellation, directory output failure. The suite was not run as a suite because pytest and the runtime libraries are not installed in the check environment. No live model call was made and no real config was touched.

## Build order

1. Proper brief: target software, version, environment, constraints, plus a non-interactive mode.
2. Secret guard both ways with word boundaries, wider terms, output scanning, safe-pattern guidance.
3. Real parsers for every format, shape checks, then target-tool validation where available.
4. Reply cleanup: strip fences, reject empty, prose and truncated output.
5. Prompt cap, send preview and redaction before upload.
6. Save safely: target check before billing, diff before force, timestamped backup, atomic write.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
