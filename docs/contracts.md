# Contracts

## Dialect

CSV is a family of dialects, not one fixed file format. This repository defaults
to RFC 4180 behavior:

- comma delimiter; double-quote quoting;
- doubled quotes inside quoted fields;
- quoted fields may contain commas and line breaks;
- CRLF record terminator on write; readers accept LF and CRLF;
- UTF-8 encoding, optional UTF-8 BOM on input;
- first row is a header by default.

The machine-readable defaults live in `schema/dialect.json`.

## Column contracts

Column contracts describe names, order, nullability, and value expectations.
Parsers and producers must not infer types from a single sample row; type
inference is documented separately and remains optional.

## Samples

`samples/` contains small public fixtures for quoting, embedded newlines,
header-only files, and UTF-8 text. Fixtures are test inputs, not application data.
