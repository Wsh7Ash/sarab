# Publishing

If publication is blocked, run:

```bash
cd "F:\prjs\Projects\projects9\Wsh7Ash-labs\sarab"
git add .
git commit -m "feat: initialize Sarab passive detection research MVP"
gh repo create "Wsh7Ash/sarab" --public --source=. --remote=origin --push --description "Passive multi-sensor aerial-object detection and fusion research platform."
./scripts/create-roadmap-issues.sh
```
