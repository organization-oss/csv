# csv

Reference CSV package: RFC 4180 parsing, dialects, encoding, and fixtures.

## Layout

| Path | Holds |
| --- | --- |
| `schema/` | canonical dialect and column-contract metadata |
| `samples/` | small valid CSV fixtures and quoting edge cases |
| `scripts/validate.py` | local validation for samples and dialect |
| `docs/` | contracts, versioning, and task queue |

## Validation

```bash
bash infra/scripts/ci.sh
```

## Rules

- Public format/asset package only.
- No application data, secrets, or personal data.
- Versioned by tag.
