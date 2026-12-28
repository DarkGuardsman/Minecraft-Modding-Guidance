# Refactoring Guru: code smells

## Source

- Name: Refactoring Guru, "Code Smells" catalog and the "Duplicate Code" page.
- URL: <https://refactoring.guru/refactoring/smells> and <https://refactoring.guru/smells/duplicate-code>
- Version: none. The site is not versioned; the pages were read on the date below.

## How it was referenced

Read online. The catalog page lists the smells in five groups. Only the "Duplicate Code" page was read in full. The "Speculative Generality" page returned HTTP 429 and was not read.

## When it was referenced

- 2026-12-28

## What it was used for

- [Java patterns and anti-patterns](../development/java/patterns-and-anti-patterns.md) — the smell groups and names, and the duplicate-code treatments.
- [Java decoupling and reuse](../development/java/decoupling-and-reuse.md) — the duplicate-code treatments.

## Facts recorded from the pages

- The catalog groups smells as Bloaters (Long Method, Large Class, Primitive Obsession, Long Parameter List, Data Clumps), Object-Orientation Abusers (Alternative Classes with Different Interfaces, Refused Bequest, Switch Statements, Temporary Field), Change Preventers (Divergent Change, Parallel Inheritance Hierarchies, Shotgun Surgery), Dispensables (Comments, Duplicate Code, Data Class, Dead Code, Lazy Class, Speculative Generality), and Couplers (Feature Envy, Inappropriate Intimacy, Incomplete Library Class, Message Chains, Middle Man).
- Change Preventers: needing to change something in one place forces many changes in other places.
- Couplers: smells that contribute to excessive coupling between classes, or show what happens when coupling is replaced by excessive delegation.
- Duplicate Code: duplication in two methods of one class is treated with Extract Method; duplication in two unrelated classes is treated with Extract Superclass, or, when that is hard, with Extract Class and use of the new component. The page notes that in very rare cases merging identical fragments makes the code less intuitive.

## Corrections

- 2026-12-28, Unverified: the individual definitions of the smells other than Duplicate Code were not read. Pages that name them rely only on the catalog's group names and group descriptions.
