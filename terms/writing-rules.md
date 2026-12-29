# Writing rules for terms

Rules for the pages under `terms`. A term page defines a name in one short
paragraph. Anything longer belongs in a documentation page.

## Layout

```text
terms/
  README.md                  quick info: what this area is, the contexts
  writing-rules.md           this page
  {context}/
    index.md                 table of every term in the context
    {term}.md                one page per term
```

- Name a term file after the term, in lowercase with hyphens. Replace dots with
  hyphens, so `MCP 2.0` is `mcp-2-0.md`.
- Add a context by creating a folder with an `index.md`, then add a row to the
  table in the root `README.md`.
- A name that exists in two contexts gets one page in each folder. Each page
  links to the other as "not to be confused with".

## Root README

Quick info only: what the area is, the list of contexts and a link to these
rules. Do not put term definitions in it.

## Reviewing documentation for terms

When adding or revising a documentation page, review it for names,
abbreviations, shorthand, and words with a meaning specific to its subject. Ask
whether a reader outside that subject—including someone who has never played
Minecraft or written code—might not know the term or might misunderstand it.
For each relevant term, add a page to the appropriate context folder and a row
to its index. Do not add ordinary words that readers are unlikely to
misunderstand. Follow the rules for [term pages](#term-page) and [context
indexes](#context-indexmd) below.

## Context index.md

A table with one row per term and these columns, in this order:

| Column              | Content                                                                 |
| ------------------- | ----------------------------------------------------------------------- |
| Term                | The term with its context, for example `MCP (AI)`                       |
| Summary             | One sentence. No line breaks inside the cell.                           |
| Details             | Link to the term's page                                                 |
| Source              | Link to the [reference document](../references/README.md) of the source |
| Verification status | One of the statuses below                                               |

Keep the rows sorted by term.

### Verification statuses

- `Verified`: the meaning in the summary appears in the source, and the page
  says the date it was read.
- `Partly verified`: some of the summary is in the source. The page says which
  part is not.
- `Informal`: the maintainers use the name, and the source does not. The page
  says who confirmed it.
- `Unverified`: no source was read for the summary.

## Term page

Each page has these parts, in this order:

1. A heading with the term and its context, and a link back to the `index.md`.
2. One paragraph that defines the term. Link the source in the paragraph.
3. A quote from the source, only when the exact wording helps. Use a block
   quote, and keep it to one or two sentences.
4. A source list with these items:
   - Source: name and link. Link the reference document and, so a reader can
     check the quote, the exact page.
   - Author: the person or organization that wrote the quoted text. Write
     `Unknown` if the source does not say.
   - Last updated: the date the source says the quoted text or page was last
     changed. Say which one it is. Write `Unknown` if the source does not say.
   - Read on: the date the quote was copied (`YYYY-MM-DD`).
   - Official name: `yes` if the name appears in the source, otherwise `no`.
   - Anything in the summary that the source does not support, marked
     `Unverified`.
5. A "More" line that links to the documentation page that explains the topic.
   If there is none yet, write `No documentation page yet`. Do not link a page
   that does not exist.

Do not explain how something works on a term page. Write a documentation page
under `minecraft`, `development` or another folder, then link it. For example,
how chunks are stored belongs on a documentation page about chunks, and the
`Chunk` term page only says what a chunk is.

## Sources

- Follow [Reference documents for sources](../AGENTS.md#reference-documents-for-sources):
  every source has a document under `references`, and the `Source` column links
  to it.
- Copy a quote exactly. Do not paraphrase inside quotation marks.
- If a source disagrees with the summary, keep the summary only if you can say
  why, and mark the difference.
