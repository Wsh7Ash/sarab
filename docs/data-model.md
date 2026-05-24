# Data Model

The baseline schema is expressed as SQL migration placeholders and JSON
fixtures. Tables:

- `sensor_nodes`
- `observations`
- `classifications`
- `tracks`
- `track_updates`
- `authorized_assets`
- `simulated_alerts`
- `model_cards`

Seed fixture keys:

- `facility`
- `sensors`
- `observations`
- `authorized_assets`

Every future ingestion path must record source permission, provenance,
timestamp, synthetic/public/private classification, and retention rules.
