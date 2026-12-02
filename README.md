# SOC case study: From failed logins to an investigation decision

**28 November 2026 | Independent practice exercise | Synthetic authentication logs**

Prepared with assistance for Surbhi Shekhawat's review and practice. Historical university Splunk coursework was completed by June 2026; original results are unavailable. This separate Python exercise is dated 28 November 2026 and its output was independently rechecked on 2 December 2026. This is a new, reproducible exercise, not recovered university evidence or an enterprise incident. All users, systems, timestamps and example addresses are fictional; no live systems were contacted. Analysis was executed using Python, not Splunk.

## Question and scope

Can a short authentication log distinguish an ordinary password mistake from an unusual multi-account failure cluster? What does the evidence support, and what remains uncertain?

The input is an 18-row CSV representing one fictitious training portal. Fields: UTC timestamp, account, source address, system and authentication outcome. The source addresses are reserved documentation examples. The investigation uses only offline analysis of the supplied records.

## Reproduce the evidence

1. Python 3.10+; no external packages or network connection required.
2. From this directory, run `python analyze.py`.
3. Compare output with `evidence/analysis_output.txt`. The source data is `data/authentication_events.csv`.

The script checks allowed outcome values and duplicate rows, counts outcomes by source, counts distinct accounts associated with failures, and checks whether a success followed failures for the same account and source. The timestamps are UTC.

## Findings and decision

**Finding 1 — multi-account anomaly, investigate/escalate.** The fictional source `198.51.100.23` generated six failures across three accounts between 09:10 and 09:15 UTC. This is different from the single-account failed-login examples, but is not proof of malicious activity. Shared egress, a training session or a configuration problem could produce related events.

**Finding 2 — successful authentication after failures, priority follow-up.** Alex succeeded from that same source at 09:16 UTC, three minutes after Alex's latest failure. A successful login raises the potential impact, but does not establish account compromise. The short log has no MFA, device, application activity or user-confirmation evidence. Escalate for further review, not as a confirmed breach.

**Comparison — likely ordinary typing error.** Casey had two failures from `192.0.2.13` followed by a success; Devon had one failure followed by a success from `192.0.2.14`. Each involved just one account. These patterns could be normal user error. In a real investigation, compare against user and device history before closing.

## Timeline (UTC)

| Time | Observation | Interpretation |
|---|---|---|
| 09:04–09:06 | Casey: two failures then success | Plausible ordinary password mistake |
| 09:10–09:15 | Six failures across Alex, Brook and Casey, same source | Unusual multi-account pattern |
| 09:16 | Alex succeeds from the same source | Prioritise validation of account activity |
| 09:18–09:25 | Other sources succeed; Devon has a single failure and success | Context, not proof of compromise or safety |

## Recommended next steps (not performed)

- Ask the identity owner to review MFA, device and session context for the unusual successful sign-in.
- Compare events with historical baselines, approved test activity and known shared network egress.
- If corroborating evidence indicates misuse, escalate under the organisation's incident response procedure and authorised containment process.
- Record the rationale, evidence, limitations and responsible owner. Avoid declaring a breach on this dataset alone.

## Lessons and limitations

The value of this exercise is separating an observed event, a suspicious pattern and a confirmed incident. Correlation supplies a reason to investigate, not proof. With only 25 minutes of synthetic data and no identity or endpoint context, severity remains provisional. No remediation was applied or tested; there was no live environment to remediate.

Next learning step: import this CSV into a practice SIEM, review field mappings, reproduce the counts, compare against Python output, and capture screenshots only after the results have been checked. That step is not claimed as complete.

## Interview practice

- Why did the multi-account pattern matter? Several accounts shared the same failing source, unlike the one-account comparisons.
- Why not declare compromise? Authentication outcome alone does not establish who acted or what happened afterwards.
- What evidence would change the decision? MFA, device/session information, user confirmation and corroborating application activity.
- What did you personally run? Re-run the script, read the CSV and verify the timeline before presenting this exercise as your own completed practice.
