# IT Help Desk Practice

A practice project with 10 **simulated** support tickets. No real users or data.

## Contents
- `tickets/`: HD-01.md to HD-10.md: symptom, priority, troubleshooting steps and escalation for each ticket
- `tickets.csv`: ticket list
- `patterns.py`: counts tickets by category to show repeating problems

## Priority
- **P1:** user blocked or security risk (target first response: 30 minutes)
- **P2:** work affected, partial workaround
- **P3:** routine request

## Rules
Verify identity before any account change. Never write passwords, recovery keys or health data in a ticket.

## Run
    python3 patterns.py
