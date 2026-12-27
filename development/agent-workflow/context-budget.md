# Context budget

Size limits for documentation files, and how to use sub-agents to keep an agent's context small. The rules that apply to this repository are summarized in [Keep files small and focused](../../AGENTS.md#keep-files-small-and-focused).

## Size limits

These limits are a starting point set by the repository maintainer. They are a decision, not a measured or sourced figure.

| File kind        | Limit         | Applies to                                                                 |
|------------------|---------------|----------------------------------------------------------------------------|
| Index file       | 2,000 tokens  | `README.md`, `AGENTS.md`, and root files such as `INDEX.md`                |
| Detailed file    | 10,000 tokens | Every other page                                                           |

- Prefer well under the limit. A page that nears it is a candidate for splitting into sub-files, see [Keep files small and focused](../../AGENTS.md#keep-files-small-and-focused).
- Token counts depend on the tokenizer. Unverified: the rough conversion of 1 token to 4 characters for English prose, which would make 2,000 tokens about 8,000 characters and 10,000 tokens about 40,000 characters. Markdown with many links and tables can use more tokens per character. What would confirm it: count a few real pages with the tokenizer of the model in use.
- Until a tokenizer count is available, use the file size in bytes as a proxy and leave margin.

## Current state

Needs confirmation: whether each existing file is within these limits. Measure the files with a tokenizer, and split any that are over, before treating the limits as met.

Byte sizes measured on 2026-12-27 (bytes only, not token counts):

- `AGENTS.md` is 8,840 bytes. That is above the 8,000-character equivalent of the 2,000-token index limit under the unverified conversion above, so detail may need to move into sub-files.
- `development/agent-workflow/agents-md.md` is 12,488 bytes. That is within the 40,000-character equivalent of the 10,000-token limit under the same conversion.
- No other Markdown file was over 7,000 bytes.

## Use sub-agents to protect context

Reading many pages or searching a large codebase in the main agent fills its context with material it only needs once. Delegate that work.

- Delegate search and reading. Ask a sub-agent to find the relevant pages, files, or code, and to return a short summary with file paths, instead of reading them all in the main agent.
- Delegate summarizing. Ask a sub-agent to summarize a long page or source, and return only what the task needs.
- Ask for evidence, not dumps. The sub-agent returns file paths, line references, and short quotes, so the main agent can open exactly what matters.
- Keep one scope per sub-agent, and do not repeat its work in the main agent after it reports.
- The sub-agent's summary is a secondary source. Open the cited page when a claim matters, and follow [Writing style: facts with sources](../../AGENTS.md#writing-style-facts-with-sources).

Reason for these rules: the maintainer's concern that a long context lowers the quality of an agent's results ("context rot"). Needs confirmation: record the studies that support this in a [reference document](../../references/README.md), and link it here. Until then, treat the rule as a working practice, not a sourced fact.
