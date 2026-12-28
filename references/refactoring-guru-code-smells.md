# Refactoring Guru: code smells

## Source

- Name: Refactoring Guru, "Code Smells" catalog, "Duplicate Code" page, and
  "Speculative Generality" page.
- URL: <https://refactoring.guru/refactoring/smells>,
  <https://refactoring.guru/smells/duplicate-code>, and
  <https://refactoring.guru/smells/speculative-generality>
- Version: none. The site is not versioned; the pages were read on the date
  below.

## How it was referenced

Read online. The catalog page lists the smells in five groups. The "Duplicate
Code" and "Speculative Generality" pages were also read.

## When it was referenced

- 2026-12-28
- 2026-12-28: Additional read of the "Speculative Generality" page.

## What it was used for

- [Java patterns and anti-patterns](../development/java/patterns-and-anti-patterns.md)
  — the smell groups and names, and the Duplicate Code and Speculative
  Generality descriptions and treatments.
- [Java decoupling and reuse](../development/java/decoupling-and-reuse.md) — the
  duplicate-code treatments.

## Facts recorded from the pages

- The catalog groups smells as Bloaters (Long Method, Large Class, Primitive
  Obsession, Long Parameter List, Data Clumps), Object-Orientation Abusers
  (Alternative Classes with Different Interfaces, Refused Bequest, Switch
  Statements, Temporary Field), Change Preventers (Divergent Change, Parallel
  Inheritance Hierarchies, Shotgun Surgery), Dispensables (Comments, Duplicate
  Code, Data Class, Dead Code, Lazy Class, Speculative Generality), and Couplers
  (Feature Envy, Inappropriate Intimacy, Incomplete Library Class, Message
  Chains, Middle Man).
- Change Preventers: needing to change something in one place forces many
  changes in other places.
- Couplers: smells that contribute to excessive coupling between classes, or
  show what happens when coupling is replaced by excessive delegation.
- Duplicate Code: duplication in two methods of one class is treated with
  Extract Method; duplication in two unrelated classes is treated with Extract
  Superclass, or, when that is hard, with Extract Class and use of the new
  component. The page notes that in very rare cases merging identical fragments
  makes the code less intuitive.
- Speculative Generality: signs include an unused class, method, field, or
  parameter; the page says this can result from anticipating future features
  that are never implemented. It lists Collapse Hierarchy, Inline Class, Inline
  Method, and Remove Parameter as possible treatments, and notes that framework
  functionality needed by users and test-only access may be legitimate
  exceptions.

## Corrections

- 2026-12-28: An earlier check reported that the "Speculative Generality" page
  returned HTTP 429. This review fetched and read that page. Other individual
  smell definitions, apart from Duplicate Code and Speculative Generality,
  remain unread; pages that name them rely only on the catalog's group names and
  group descriptions.
