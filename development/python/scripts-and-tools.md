# Python scripts and tools

## Reuse code and libraries

Before implementing functionality, search the project for an existing helper or
dependency that already meets the need. Check the standard library for common
tasks before adding a dependency; it includes modules such as
[`argparse`, `pathlib`, `subprocess`, and `logging`](../../references/python-documentation.md).

For functionality not covered by the project or standard library, assess an
established third-party library before recreating substantial common
functionality. Check that the source is trusted, the project is maintained and
used, the library supports the project’s Python versions, and its behavior and
security status fit the need. Add only necessary dependencies, declare them
using the project’s
[dependency and packaging guidance](dependencies-and-packaging.md), and keep
them updated. OWASP’s
[library guidance](../../references/owasp-developer-guide.md) recommends
trusted, maintained, widely used libraries, reviewing necessity and safe use,
and minimizing the behavior exposed through a dependency. These checks reduce
risk; they do not prove a dependency is safe.

## Command-line interface

Use [`argparse`](../../references/python-documentation.md) for conventional
command-line options and positional arguments; it provides help and usage
messages and reports invalid arguments. Validate application-specific
constraints explicitly, and define clear exit statuses: `0` for success and
nonzero for failure, as described by Python’s
[`sys.exit`](../../references/python-documentation.md).

Keep reusable operations separate from argument parsing. Put script invocation
behind a `main()` function and an `if __name__ == "__main__":` guard so
importing the module does not run the command-line workflow; see the Python
tutorial’s [module guidance](../../references/python-documentation.md).

## File and process effects

Make input paths, output paths, and working-directory assumptions explicit. Use
[`pathlib`](../../references/python-documentation.md) for filesystem paths where
it fits; its `Path` type represents paths using the current platform’s
conventions. Make overwrites and deletions visible to the caller, require clear
opt-in for destructive actions, and provide a preview mode when it is useful.
Make repeated runs safe where practical.

Use [`subprocess.run()`](../../references/python-documentation.md) for process
calls it can handle. Pass arguments as a sequence, check the return status, and
set a timeout or working directory when the operation needs one. Avoid
`shell=True` unless shell behavior is required; Python’s subprocess
documentation explains the additional quoting and injection risks when a shell
is invoked.

## Output, configuration, and tests

If standard output is intended for machine-readable results or piping, write
only those results there; send human-facing diagnostics to standard error or
logging. Use Python’s [`logging`](../../references/python-documentation.md)
module when configurable diagnostic logging is useful. Do not hard-code or
commit secrets, and do not write passwords, tokens, keys, or other secrets to
logs; follow the deployment’s approved secret-delivery mechanism. See OWASP
guidance on
[secret management](../../references/owasp-secrets-management-cheat-sheet.md)
and [data to exclude from logs](../../references/owasp-logging-cheat-sheet.md).

Test valid and invalid arguments, failure statuses, and filesystem effects. Use
isolated temporary directories for tests that read or write files; Python’s
[`tempfile`](../../references/python-documentation.md) provides temporary
directories with automatic cleanup. Follow the repository’s
[general testing guidance](../testing/README.md).
