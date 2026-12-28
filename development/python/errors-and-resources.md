# Python errors and resources

Catch specific exceptions that the code can meaningfully handle, and let
unexpected exceptions propagate instead of silently swallowing them. The Python
tutorial’s
[exception-handling guidance](../../references/python-documentation.md)
describes this approach.

Use a `with` statement for resources that provide a context manager, such as
files. The context manager performs the resource’s cleanup when the block
finishes, including when an error occurs.
