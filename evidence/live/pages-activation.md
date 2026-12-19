# Pages activation, 2026-12-19

Command: gh api -X POST repos/sonixz/rattle-lab/pages -f build_type=workflow (existing gh login, no new credential).

```json
{"build_type":"workflow","html_url":"https://sonixz.github.io/rattle-lab/","https_enforced":true,"public":true,"status":null}
{"deployment_branch_policy":{"custom_branch_policies":true,"protected_branches":false},"name":"github-pages","protection_rules":["branch_policy"]}
```
