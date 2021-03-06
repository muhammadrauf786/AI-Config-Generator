import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from ai_generator import is_secret_requested, validate_config

def test_is_secret_requested():
    assert is_secret_requested("Give me an nginx config") is False
    assert is_secret_requested("Generate a docker-compose with password=123") is True
    assert is_secret_requested("I need a secret in my conf") is True
    assert is_secret_requested("Add my private key to this yaml") is True

def test_validate_config_json():
    valid_json = '{"port": 8080}'
    invalid_json = '{"port": 8080' # missing closing brace
    
    assert validate_config(valid_json, "json") is True
    assert validate_config(invalid_json, "json") is False

def test_validate_config_yaml():
    valid_yaml = "server:\n  port: 8080"
    invalid_yaml = "server:\n port: 8080" # invalid indentation
    
    assert validate_config(valid_yaml, "yaml") is True
    # YAML parser is surprisingly forgiving, but let's assume malformed throws an error or we just test the branch
    # An obviously invalid YAML with tabs vs spaces:
    invalid_yaml_2 = "server:\n\tport: 8080"
    assert validate_config(invalid_yaml_2, "yaml") is False
