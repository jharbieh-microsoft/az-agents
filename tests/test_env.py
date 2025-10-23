import os


def test_env_placeholders_present():
    """Check that a .env file exists and contains expected placeholder keys (not values)."""
    env_path = ".env"
    assert os.path.exists(env_path), ".env file should exist in repo root for local setup guidance"

    with open(env_path, "r", encoding="utf-8") as fh:
        content = fh.read()

    # Ensure the env file contains expected keys (placeholders allowed)
    for key in (
        "AZURE_OPENAI_ENDPOINT",
        "AZURE_OPENAI_RESPONSES_DEPLOYMENT_NAME",
        "AZURE_OPENAI_API_VERSION",
        "AZURE_OPENAI_API_KEY",
    ):
        assert key in content, f"{key} should be present (placeholder OK) in .env"
