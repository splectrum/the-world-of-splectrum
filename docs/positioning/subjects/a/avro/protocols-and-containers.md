---
layout: default
lastmod: 2026-12-31
title: "Avro Files, Messages and Remote Calls"
description: "How the Avro schema travels with the data: in object container files, by a fingerprint in single messages, and by a handshake in remote calls."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Apache Avro](/positioning/subjects/a/avro/) > Avro Files, Messages and Remote Calls

# Avro Files, Messages and Remote Calls

Data written with Avro cannot be read without the schema of its writer. So the schema has to reach the reader too, and how it does so depends on what is sent. A file can hold it, two programs in conversation can exchange it once, and a single message can carry a short sign by which it is found.

---

## Files

**Object container files** hold many records written with the same schema. At the head of the file stands the schema, as JSON, together with the name of the compression used. Whoever opens the file therefore finds in it all that is needed to read it, and can [resolve](/positioning/subjects/a/avro/schema-resolution/) the schema against their own.

**Blocks.** The records follow in blocks, and each block ends with the same sixteen bytes, chosen at random for the file. Such a *sync marker* lets a program that starts reading in the middle find where the next block begins. A large file can so be divided among many machines. Each block can be compressed by itself. Every implementation must know the method *deflate*, and others, such as *snappy* and *zstandard*, are optional.

---

## Single messages

**Single-object encoding** is for a record that is kept or sent alone, for instance in a queue of messages. A full schema would often be longer than the record. In its place stand two bytes that mark the message as Avro and a *fingerprint* of the schema, eight bytes long. The reader looks up the schema that belongs to the fingerprint.

**Fingerprints.** A fingerprint is a short number computed from a longer text. Two schemas may differ only in spaces or in the order of their attributes and still mean the same. So the schema is first brought into a fixed form, the *Parsing Canonical Form*, and the fingerprint is taken of that. The specification recommends three methods. The shortest, with eight bytes, is enough to tell apart the schemas in a store of up to a million. Where longer ones can be afforded, it recommends SHA-256.

---

## Remote calls

**Protocols.** With Avro one program can also call a function of another over a network (*remote procedure call*, RPC). A *protocol* lists the messages that can be exchanged. Each has a request, a response and, if needed, the errors that may occur, and all of them are described by schemas. Like schemas, protocols are written in JSON or in Avro IDL.

**The handshake.** Before they exchange data, client and server make sure that each has the other's protocol. To send it in full each time would be wasteful, so each first sends a fingerprint of it (an MD5 hash). Only if the other side does not know the fingerprint is the whole protocol sent, and then kept for later. Over a connection that stays open this happens once. Where each call stands alone, as with HTTP, a handshake goes with every request, but it is mostly just the fingerprints. The details are in the [specification](#avro-spec).

---

## References

- <span id="avro-spec"></span>**Apache Software Foundation** (n.d.). [Apache Avro specification](https://avro.apache.org/docs/++version++/specification/). Apache Avro documentation.
