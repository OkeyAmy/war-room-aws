"""
WAR ROOM — Test Ping: OpenAI + Speechmatics Surface
Verifies that OpenAI and Speechmatics environment variables are configured.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))


def test_openai_api_key_exists():
    """Check that OPENAI_API_KEY is set in environment."""
    api_key = os.environ.get("OPENAI_API_KEY", "")
    assert api_key, "OPENAI_API_KEY is not set in .env"
    assert api_key != "your-openai-api-key", "OPENAI_API_KEY is still the placeholder value"
    print(f"  OPENAI_API_KEY is set ({api_key[:10]}...)")


def test_openai_base_url_configured():
    """Check that OPENAI_BASE_URL is set."""
    base_url = os.environ.get("OPENAI_BASE_URL", "")
    assert base_url, "OPENAI_BASE_URL is not set in .env"
    assert "api.openai.com" in base_url, (
        f"OPENAI_BASE_URL does not look like an OpenAI endpoint: {base_url}"
    )
    print(f"  OPENAI_BASE_URL = {base_url}")


def test_speechmatics_credentials_present():
    """Check that SPEECHMATICS_API_KEY is set for the voice layer."""
    api_key = os.environ.get("SPEECHMATICS_API_KEY", "")
    assert api_key, "SPEECHMATICS_API_KEY is not set in .env"
    assert api_key != "your-speechmatics-api-key", "SPEECHMATICS_API_KEY is still the placeholder"
    print(f"  SPEECHMATICS_API_KEY is set ({api_key[:8]}...)")


if __name__ == "__main__":
    print("\n WAR ROOM — OpenAI + Speechmatics Surface Test\n" + "=" * 50)

    tests = [
        ("OpenAI API Key", test_openai_api_key_exists),
        ("OpenAI Base URL", test_openai_base_url_configured),
        ("Speechmatics API Key", test_speechmatics_credentials_present),
    ]

    passed = 0
    failed = 0
    for name, test_fn in tests:
        try:
            print(f"\n  {name}...")
            test_fn()
            passed += 1
        except Exception as exc:
            print(f"  FAILED: {exc}")
            failed += 1

    print(f"\n{'=' * 50}")
    print(f"Results: {passed} passed, {failed} failed")
    if failed == 0:
        print("All OpenAI + Speechmatics surface checks passed!")
    else:
        print("Some checks failed — verify OPENAI_API_KEY, OPENAI_BASE_URL, and SPEECHMATICS_API_KEY")
