#!/usr/bin/env bash
set -euo pipefail
REPO="Wsh7Ash/sarab"
gh label create "good first issue" --repo "$REPO" --color "7057ff" --description "Approachable contribution" --force
gh label create "help wanted" --repo "$REPO" --color "008672" --description "Community assistance welcome" --force
gh label create "documentation" --repo "$REPO" --color "0075ca" --description "Documentation improvements" --force
gh label create "security" --repo "$REPO" --color "d73a4a" --description "Security/privacy work" --force
gh label create "roadmap" --repo "$REPO" --color "fbca04" --description "Planned capability" --force
gh issue create --repo "Wsh7Ash/sarab" --title "Synthetic dataset generator" --label "roadmap" --body "Scope: implement Synthetic dataset generator for Sarab. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/sarab" --title "acoustic benchmark" --label "roadmap" --body "Scope: implement acoustic benchmark for Sarab. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/sarab" --title "visual-model adapter interface" --label "roadmap" --body "Scope: implement visual-model adapter interface for Sarab. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/sarab" --title "authorized asset registry" --label "roadmap" --body "Scope: implement authorized asset registry for Sarab. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/sarab" --title "model-card translation" --label "roadmap" --body "Scope: implement model-card translation for Sarab. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
