# Java SE API documentation

## Source

- Name: Java SE API documentation (Javadoc), official Oracle site.
- URL: <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/>
- Version: Java SE 21 for `java.lang.Object`, `java.lang.Record`,
  `java.util.Objects`, `java.util.Optional`, `java.util.List`, and
  `java.util.concurrent`. The `Optional` API note was also confirmed in the Java
  SE 11 Javadoc
  (<https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/util/Optional.html>)
  and the Java SE 17 Javadoc, through search results quoting the page.

## How it was referenced

Read online. The `Objects`, `Optional`, `List`, `Object` (`equals` and
`hashCode`), `Record`, and `java.util.concurrent` pages were fetched. The
`Object` fetch was truncated; its contract was also checked in Oracle Javadoc
search-result excerpts. The `Record` page's description and method details and
the package summary's memory-consistency section were visible in the fetched
text.

## When it was referenced

- 2026-12-28
- 2026-12-28: Additional check of `Object.equals`, `Object.hashCode`, `Record`,
  and `java.util.concurrent` memory-consistency properties.

## What it was used for

- [Java nullness and contracts](../development/java/nullness-and-contracts.md) —
  `Objects.requireNonNull` (parameter validation in methods and constructors)
  and the `Optional` API note (return type for "no result"; an `Optional`
  variable should never itself be `null`).
- [Java mutability and ownership](../development/java/mutability-and-ownership.md)
  — `List.copyOf` (since Java 10; throws `NullPointerException` if the
  collection is null or contains nulls).
- [Java collections, generics, and equality](../development/java/collections-generics-and-equality.md)
  — the `Object.equals` and `Object.hashCode` contract, plus record equality and
  hashing.
- [Java mutability and ownership](../development/java/mutability-and-ownership.md)
  — records are shallowly immutable; mutable components can require defensive
  copies in an explicit canonical constructor.
- [Java concurrency](../development/java/concurrency.md) — memory-consistency
  properties for monitor locks, `volatile`, threads, and `java.util.concurrent`
  operations.

## Corrections

- 2026-12-28: An earlier check could not read the `java.lang.Object` and
  `java.lang.Record` pages because they returned HTTP 429. In this review, both
  Java SE 21 pages were fetched; the `Object.equals`/`hashCode` contract and the
  `Record` behavior cited above were confirmed. The `Object` fetch output was
  truncated, so its contract was also checked in Oracle search-result excerpts.
