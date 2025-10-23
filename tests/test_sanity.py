def test_imports_compile():
    """Sanity check: ensure core example files compile (syntax only)."""
    import py_compile
    files = [
        "ai-foundry-local-app.py",
        "ai-foundry-local-openai-app.py",
        "ai-foundry-local-openai-app-streaming.py",
        "ai-foundry-agent-framework-azure-oai.py",
    ]
    for f in files:
        # This will raise a PyCompileError if syntax is invalid
        py_compile.compile(f, doraise=True)
