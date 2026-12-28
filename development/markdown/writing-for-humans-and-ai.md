# Writing for people and AI agents

Organize documentation around what readers need to do or understand. Make the
relevant information easy to find, and give AI agents concise entry points to
deeper guidance rather than copying all instructions into one file.

## Start with the reader's goal

- Use task-oriented pages for procedures and concept-oriented pages for
  explanations. Google’s
  [heading guidance](../../references/google-developer-style-guide.md)
  recommends descriptive task headings that start with a base-form verb and
  conceptual headings that use noun phrases.
- For a multi-step procedure, use an ordered list with one instruction per step.
  Say where an action takes place when that could be unclear, and include the
  steps needed to complete the procedure. See Microsoft's guidance on
  [scannability, multiple-step procedures, and writing steps](../../references/microsoft-style-guide-procedures.md).
- Use headings that tell readers what the page or section covers, and keep the
  heading hierarchy logical. See Google's
  [heading guidance](../../references/google-developer-style-guide.md).

## Keep pages navigable

- Keep folder indexes brief and link to focused pages for detail. Give each page
  one main topic and link to the page that owns a fact instead of copying it.
- Use descriptive links and relative paths; the
  [project layout rules](../../AGENTS.md#project-layout) require relative links
  so the pages can be published as a static site.
- Keep a page focused, but do not claim that a particular file or token limit is
  a universal threshold for readability or AI performance. This repository's
  limits are maintainer-set starting points; see
  [Context budget](../agent-workflow/context-budget.md).

## Keep agent guidance complementary

- Use `README.md` pages for human-facing overviews and `AGENTS.md` for concise,
  predictable agent context that points to applicable details. The
  [AGENTS.md format overview](../../references/agents-md-format.md) describes
  the two as complementary rather than interchangeable.
- Map tasks or file types to relevant guidance pages, and keep project-specific
  facts in the project's own documentation. See
  [Creating and maintaining AGENTS.md](../agent-workflow/agents-md.md).
- Keep tool-specific agent files as pointers to the main instructions unless a
  tool requires unique settings. Avoid maintaining multiple copies of the same
  rule.

## Make claims checkable

State verified facts with their source, mark uncertainty clearly, and record
corrections when evidence changes. Follow
[Writing style: facts with sources](../../AGENTS.md#writing-style-facts-with-sources)
and
[Reference documents for sources](../../AGENTS.md#reference-documents-for-sources).
