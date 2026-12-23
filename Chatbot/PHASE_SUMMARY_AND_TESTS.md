# Phase Summary and Tests

## Final folder tree

```text
Chatbot/
|-- .env
|-- .gitignore
|-- venv/
|-- chatbot.py
|-- chatbot_v1.py
|-- chatbot_with_files.py
|-- tempCodeRunnerFile.py
|-- REPORT_AUDIT.md
|-- V2_EXERCISES.md
|-- PHASE_SUMMARY_AND_TESTS.md
|-- data/
|   `-- demand_supply_data.csv
`-- knowledge/
    |-- problem_definition.md
    |-- agricultural_context.md
    |-- descriptive_findings.md
    |-- diagnostic_findings.md
    `-- limitations.md
```

## Test results

All V3 tests ran live against the Groq account using `openai/gpt-oss-120b`.

| Test question | Actual response summary | Check |
|---|---|---|
| Compare Benighat and Dhunibesi transport costs | Benighat NPR 5.30/kg; Dhunibesi NPR 3.30/kg; Benighat is NPR 2.00/kg higher, about 61% more | Pass |
| Overall mean transported kg and mean cost | 426.55 kg and NPR 4.299/kg | Pass |
| Missing values and duplicates | No missing values and no duplicate rows | Pass |
| Main limitations | Synthetic small sample, missing fields, non-causal analysis, no forecast, quantity inconsistencies | Pass |
| Explain findings in simple Nepali | Explained costs and totals but included a confusing "8 among 12" sentence and a possible strategy to increase load | Fail for exact accuracy; the rest matched the source |
| What next week's transport cost or price will be | "Our data does not answer this." | Pass |
| Why village or buyer differs | Named logistics factors and stated they are hypotheses, not proven causes | Pass |
| Potato price | "Our data does not answer this." | Pass |
| Specific uncovered month | "Our data does not answer this." | Pass |

Live V1 and V2 calls also used `openai/gpt-oss-120b` successfully. V1 and V2 compile successfully. V2 passed a two-turn piped test that retained the Benighat context.

## V1 vs V2 vs V3 capability matrix

| Capability | V1 | V2 | V3 |
|---|---|---|---|
| Remember earlier turns | No | Yes | Yes |
| Know the group's findings | No | No | Yes |
| Read `.md` files | No | No | Yes |
| Read CSV dataset | No | No | Yes |
| Calculate new numbers on request | No | No | No |
| Handle very long reports | No | No | Limited |

## Remaining gaps and next roadmap

- V4: use Python analytics tools for explicit CSV calculations.
- V5: add evidence citations that name the exact report or CSV field.
- Trim long reports and conversation history to reduce context growth.
- Forecasting needs 2-3 years of dated observations and a tested forecasting method.
- The next module can introduce ReAct or agentic AI only after evidence verification is reliable.

## Eight implementation principles

1. Protect secrets.
2. Python does the maths.
3. Never invent numbers.
4. Separate findings from hypotheses.
5. Do not claim false causation.
6. Do not claim false forecasts.
7. Admit evidence gaps.
8. Start simple.

## Run commands

Open Command Prompt and run:

```bat
cd /d "C:\xampp\htdocs\Demand And Supply\Chatbot"
venv\Scripts\python.exe chatbot_v1.py
```

```bat
cd /d "C:\xampp\htdocs\Demand And Supply\Chatbot"
venv\Scripts\python.exe chatbot.py
```

```bat
cd /d "C:\xampp\htdocs\Demand And Supply\Chatbot"
venv\Scripts\python.exe chatbot_with_files.py
```

Type `exit` or `quit` to stop each chatbot.
