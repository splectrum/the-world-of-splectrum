---
layout: default
lastmod: 2026-12-31
title: "Avro Schemas and Encoding"
description: "How an Avro schema is written in JSON, its primitive, complex and logical types, and how values become bytes in the binary and JSON encodings."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Apache Avro](/positioning/subjects/a/avro/) > Avro Schemas and Encoding

# Avro Schemas and Encoding

In Avro a *schema* describes the form of the data, and an *encoding* turns a value of that form into bytes. The two belong together. The bytes hold the values and almost nothing else, with no names of fields and no types, so that whoever reads them has to follow the schema step by step.

---

## The schema

**Schemas in JSON.** A schema is itself a piece of data, written in [JSON](https://en.wikipedia.org/wiki/JSON), so that every language that can read JSON can read it. It is one of three things: the name of a type, a description of a type, or a list of types from which one may be chosen. Most schemas describe a *record*, a set of named fields:

```json
{
  "type": "record",
  "name": "User",
  "fields": [
    {"name": "id", "type": "long"},
    {"name": "name", "type": "string"},
    {"name": "email", "type": ["null", "string"], "default": null}
  ]
}
```

Schemas can also be written in [Avro IDL](https://avro.apache.org/docs/++version++/idl-language/), a shorter notation that looks like program code and is translated into JSON.

---

## Types

**Primitive types** are the simple values from which all others are built. There are eight: `null`, `boolean`, `int` and `long` (whole numbers of 32 and 64 bits), `float` and `double` (numbers with a fraction), `bytes` and `string`.

**Complex types** put them together. There are six:

- a **record** has named fields in a fixed order, each with its own type;
- an **enum** is one of a list of names, such as the suits of a pack of cards;
- an **array** is a row of values of one type;
- a **map** gives each of a number of text keys a value of one type;
- a **union** is a value of one of several types, so that a field that may be empty is a union with `null`, as `email` is above;
- a **fixed** holds a fixed number of bytes.

Records, enums and fixed types carry a name. By these names a reader later [matches](/positioning/subjects/a/avro/schema-resolution/) its own schema with that of the writer.

**Logical types** say how a value is to be understood. A date, for example, is stored as an `int` that counts the days from 1 January 1970. The schema marks this `int` as a `date`, and the bytes stay the same. A program that does not know the logical type ignores the mark and reads the number. Decimal numbers, times of day, points in time, durations and identifiers (`uuid`) are treated in the same way.

---

## Encoding

**The binary encoding** writes the values in the order of the schema and adds as little as possible. A record is just its fields one after another. Where the schema does not settle how long something is, a number in front says so:

- text and `bytes` begin with their length;
- arrays and maps are written in blocks, each with the number of its items in front, and a block of zero items ends them;
- a union begins with the position of the chosen type in the list, and an enum is only such a position.

Whole numbers take fewer bytes the closer they are to zero. For this Avro uses a *variable-length* code, in which each byte says whether another follows. A *zig-zag* order, 0, −1, 1, −2, 2, keeps small negative numbers short as well.

**The JSON encoding** writes the same values as text that people can read, which helps in looking for errors. It too needs the schema, since JSON does not tell an `int` from a `long`. A value of a union is written together with the name of its type, as in `{"string": "abc"}`, and only `null` stands alone.

**The sort order.** The specification also fixes in which order values stand. So data written by one system can be sorted by another, and the encoded bytes can be compared without first turning them back into values. All details are in the [specification](#avro-spec).

---

## References

- <span id="avro-spec"></span>**Apache Software Foundation** (n.d.). [Apache Avro specification](https://avro.apache.org/docs/++version++/specification/). Apache Avro documentation.
