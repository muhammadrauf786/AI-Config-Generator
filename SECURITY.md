# Security Policy

Supported version: v0.1.0, the initial public release.

Known limits: the secret check is four substrings and misses API keys, credentials and bearer tokens while refusing innocent wording. Generated content is never scanned for secrets. Descriptions are sent to the model provider whole with no preview or redaction. XML, INI and CONF are not validated, invalid YAML can still be saved, and force overwrites without backup. Never deploy generated config without reading it and running the target tool check.

Report vulnerabilities through the repository issue tracker without sensitive details, or contact the maintainer through his public profile.
