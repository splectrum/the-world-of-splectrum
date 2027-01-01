---
layout: default
lastmod: 2026-12-31
title: "Avro Schema Resolution"
description: "How Avro reads data written with an older or newer schema: matching by name, defaults, aliases, wider types, and which changes to a schema are safe."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Apache Avro](/positioning/subjects/a/avro/) > Avro Schema Resolution

# Avro Schema Resolution

Programs change, and with them the form of their data. A field is added or renamed, while old files remain and other programs have not yet been updated. This is called *schema evolution*. In Avro data is always written with one schema, the **writer's schema**, and read into another, the **reader's schema**. *Schema resolution* is the set of rules by which the reader gets from the one to the other.

---

## Matching

**Matching by name.** Which field of the writer is which field of the reader? [Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) settles this by a number that stands beside each value and may never be given to another field ([Martin Kleppmann](#kleppmann-2012), 2012, compares the two byte by byte). The [bytes of Avro](/positioning/subjects/a/avro/schemas-and-encoding/) hold no such number. The reader has both schemas and looks for the same name in each. The order of the fields therefore does not matter, but their names do.

**Fields on one side only.** If the writer has a field that the reader does not know, its value is passed over. If the reader expects a field that the writer did not have, it takes the *default* given for this field in its own schema. Without a default the reading fails. For this reason a new field should have one.

**Differing types.** A reader may expect a wider type than was written. An `int` can be read as a `long`, `float` or `double`, a `long` as a `float` or `double`, and a `float` as a `double`. The reverse is an error, since something could be lost. `string` and `bytes` can each be read as the other. If the data holds an enum name that the reader does not have, the default of the reader's enum is used, or the reading fails. In a union the reader takes the first of its types that matches what was written.

**Aliases** make it possible to rename a field, which matching by name would otherwise forbid. If the reader's schema calls a field `name` and lists `username` among its aliases, data written under the old name can still be read.

---

## Changing a schema

**Compatible changes** are those that these rules can absorb. What counts as one depends on who changes first, the writer or the reader:

- **backward compatible** is a change after which a new reader can read old data, such as removing a field, or adding one with a default;
- **forward compatible** is a change after which an old reader can read new data, such as adding a field, or removing one that had a default;
- **fully compatible** is a change that is both, such as adding or removing a field with a default.

**Finding the writer's schema.** All of this works only if the reader can get the exact schema with which the data was written. How it gets it depends on where the data is, and is told under [Avro files, messages and remote calls](/positioning/subjects/a/avro/protocols-and-containers/). Files and messages can then outlive the programs that wrote them, and not all programs have to be updated on the same day. Whether a new schema is compatible can also be checked before it is used, as a [schema registry](/positioning/subjects/a/avro/ecosystem/) does.

The complete rules are in the [specification](#avro-spec). What such changes mean for a large system is told in Kleppmann's [*Designing Data-Intensive Applications*](#kleppmann-2017) (first edition, ch. 4).

---

## References

- <span id="avro-spec"></span>**Apache Software Foundation** (n.d.). [Apache Avro specification](https://avro.apache.org/docs/++version++/specification/). Apache Avro documentation.
- <span id="kleppmann-2012"></span>**[Kleppmann, Martin](/positioning/persons/k/kleppmann/)** (2012). [Schema evolution in Avro, Protocol Buffers and Thrift](https://martin.kleppmann.com/2012/12/05/schema-evolution-in-avro-protocol-buffers-thrift.html). Blog post, 5 December 2012.
- <span id="kleppmann-2017"></span>**[Kleppmann, Martin](/positioning/persons/k/kleppmann/)** (2017). *Designing Data-Intensive Applications*. Sebastopol, CA: O'Reilly Media. Second edition, with Chris Riccomini, 2026 ([publisher's page](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781098119058/)).
