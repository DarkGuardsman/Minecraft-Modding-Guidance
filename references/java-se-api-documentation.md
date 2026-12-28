# Java SE API documentation

## Source

- Name: Java SE API documentation (Javadoc), official Oracle site.
- URL: <https://docs.oracle.com/en/java/javase/21/docs/api/java.base/>
- Version: Java SE 21 for `java.util.Objects`, `java.util.Optional`, and `java.util.List`. The `Optional` API note was also confirmed in the Java SE 11 Javadoc (<https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/util/Optional.html>) and the Java SE 17 Javadoc, through search results quoting the page.

## How it was referenced

Read online. The `Objects`, `Optional`, and `List` pages were fetched, but the tool truncated long parts of each page. The statements below were seen in the fetched text or in search results quoting the Oracle Javadoc.

## When it was referenced

- 2026-12-28

## What it was used for

- [Java nullness and contracts](../development/java/nullness-and-contracts.md) — `Objects.requireNonNull` (parameter validation in methods and constructors) and the `Optional` API note (return type for "no result"; an `Optional` variable should never itself be `null`).
- [Java mutability and ownership](../development/java/mutability-and-ownership.md) — `List.copyOf` (since Java 10; throws `NullPointerException` if the collection is null or contains nulls).
- [Java collections, generics, and equality](../development/java/collections-generics-and-equality.md) — the `Object.equals` and `Object.hashCode` contract, see Corrections.

## Corrections

- 2026-12-28, Unverified: the `java.lang.Object` and `java.lang.Record` Javadoc pages returned HTTP 429 and were not read directly. The `equals`/`hashCode` contract text used in the Java pages was seen only in secondary pages that quote the Javadoc. Confirm it against the `Object` Javadoc for the project's Java version, then replace this entry with the confirmed statement.
