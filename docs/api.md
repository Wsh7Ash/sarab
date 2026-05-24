# API

OpenAPI 3.1 lives at `docs/openapi.yaml`. The standard local endpoints are:

- `GET /health`
- `GET /api/v1/summary`
- `GET /api/v1/samples`
- `POST /api/v1/demo/run`

Project-specific contract endpoints:

- `GET /v1/sensors`
- `POST /v1/observations/simulated`
- `POST /v1/scenarios/{name}/start`
- `GET /v1/tracks`
- `POST /v1/alerts/{id}/acknowledge`
- `GET /v1/model-cards`

The MVP returns synthetic mock-adapter payloads for contract endpoints that are
not part of the core local demo path. These responses are intentional: they let
client code exercise workflows without connecting to regulated, private, or
unsafe external systems.
