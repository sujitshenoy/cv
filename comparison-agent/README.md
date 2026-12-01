# Comparison Framework Agent

Give it two or more things to compare. It returns a **comparison model**, not a verdict. The model includes:

- a description, the decision question, the audiences, and the scope
- 4–8 dimensions of measurable criteria, each with a definition, a measurement method, data sources, a 1–5 rubric, a weight, and a deal-breaker flag
- alternative weighting profiles for different buyer priorities
- the scoring method, a sensitivity check, a data collection checklist, common pitfalls, and an output table template

The agent never scores the items or picks a winner. Each framework is neutral and reusable, so it can be sold or licensed to any organisation facing that decision.

## Use it

```bash
pip install -r requirements.txt
```

```bash
export ANTHROPIC_API_KEY=...
```

```bash
python agent.py "Salesforce" "HubSpot" "Zoho CRM" -c "mid-size B2B, 150 users, EU" -o crm.md
```

```bash
python agent.py "Remote work" "Hybrid" "Office-first" -f json -o work.json
```

Options: `-c` adds context (industry, audience, budget, region). `-f md|json` sets the output format. `-o FILE` writes the result to a file.

The agent also checks that criterion weights and each weighting profile add up to 100, and prints a warning if they don't.

## No-code use

Paste `SYSTEM_PROMPT.md` into a Claude Project, or into any assistant's custom instructions. Then type the items you want to compare.

## Files

| File | Purpose |
|---|---|
| `SYSTEM_PROMPT.md` | The agent's instructions (portable) |
| `agent.py` | CLI with schema-validated output: Markdown or JSON |
| `examples/crm-example.md` / `.json` | Hand-written sample showing the output format |

## Selling ideas

- **Framework library:** pre-generated frameworks for common decisions (CRMs, cloud providers, EVs, MBA programs, cities to relocate to).
- **Custom frameworks:** tailored to a client's industry and constraints, using `-c`.
- **Filled-in comparisons:** an upsell where you gather the evidence and complete the output template for the client.
- **JSON feed:** plugs into a client's own tools, scorecards, or procurement software.
