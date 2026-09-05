# SOC Monitoring with Splunk

A controlled learning lab for turning authentication and system events into searches, dashboard views and a repeatable first-pass investigation record.

> **Status:** Public rebuild planned. Searches and screenshots will be added only after they are reproduced and checked.

## Investigation question

How can repeated failed authentication events be separated from ordinary user error and investigated as a potentially suspicious pattern?

## Environment

- Splunk
- Controlled or sample Windows authentication data
- SPL searches
- Dashboard panels
- Investigation timeline and triage notes

## Workflow

1. Identify the available source types, fields and timestamp behaviour.
2. Establish the user, host and source context for authentication events.
3. Search for repeated failure patterns and unusual timing.
4. Compare suspicious activity with surrounding successful authentication.
5. Create a timeline and record the evidence reviewed.
6. Decide whether to close, investigate further or escalate.

## Evidence standard

Each published detection will include the SPL query, the question it answers, a sanitised result screenshot, known limitations and the next investigation step. A dashboard alone is not presented as proof of an incident.

## Planned repository structure

```text
soc-monitoring-splunk/
├── README.md
├── searches/
├── dashboards/
├── evidence/
├── investigation/
└── lessons-learned.md
```

## What I can explain in an interview

- The difference between an event, a detection signal and an incident.
- Why authentication context matters before escalation.
- How to document a reproducible investigation timeline.
- Why a useful search begins with a clear analytical question.

## Responsible scope

This project uses controlled or sample data and does not claim experience inside a live enterprise SOC.

