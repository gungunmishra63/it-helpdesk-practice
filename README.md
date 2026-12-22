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
- ## Tickets
- [Account locked](HD-01.md)
- [Forgotten password](HD-02.md)
- [Mac FileVault recovery key](HD-03.md)
- [Windows BitLocker recovery](HD-04.md)
- [Wi-Fi without internet](HD-05.md)
- [Application access request](HD-06.md)
- [Email not syncing](HD-07.md)
- [Suspicious email clicked](HD-08.md)
- [Printer not printing](HD-09.md)
- [Repeat lockout](HD-10.md)

## Rules
Verify identity before any account change. Never write passwords, recovery keys or health data in a ticket.

## Run
    python3 patterns.py
