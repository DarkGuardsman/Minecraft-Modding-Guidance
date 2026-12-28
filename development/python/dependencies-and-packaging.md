# Python dependencies and packaging

Use a project virtual environment for development dependencies so package
installations are isolated from the system Python installation. The standard
library’s [`venv` module](../../references/python-documentation.md) provides
virtual environments.

For a distributable package, declare project metadata and dependencies in
`pyproject.toml` using the relevant tables described in the
[Python Packaging User Guide](../../references/python-packaging-user-guide.md).
Keep the declared Python requirement aligned with the versions the project
supports.
