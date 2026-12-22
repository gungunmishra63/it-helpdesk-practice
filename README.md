# IT Help Desk Practice

<div align="center">

  <a href="https://github.com/gungunmishra63/it-helpdesk-practice">
    <img src="https://img.shields.io/badge/📂_View_Project-GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="View IT Help Desk Practice on GitHub" />
  </a>

  <p><strong>A hands-on IT support practice project featuring simulated help desk tickets, troubleshooting workflows, prioritization, and escalation.</strong></p>

  <img src="https://img.shields.io/badge/Project-IT%20Support-2563EB" alt="IT Support project" />
  <img src="https://img.shields.io/badge/Tickets-10%20Simulated-0F766E" alt="10 simulated tickets" />
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python" />

</div>

---

## 📌 Project Overview

**IT Help Desk Practice** is a small practice repository designed to demonstrate foundational IT support skills through 10 simulated service-desk tickets. Each ticket documents the reported symptom, priority, troubleshooting steps, and escalation guidance.

The scenarios cover common support situations across account access, endpoint security, connectivity, email, applications, and hardware.

> **Note:** All tickets and examples are simulated for learning purposes. They do not represent real users, incidents, or customer data.

## 🧰 What’s Included

- **10 simulated support tickets** with symptoms, priority, troubleshooting steps, and escalation notes.
- **Ticket priority framework** to distinguish urgent incidents from routine requests.
- **Troubleshooting documentation** for common desktop and user-access issues.
- **Python ticket-pattern script** to count tickets by category.
- **CSV ticket list** for a simple structured overview.

## 🎫 Ticket Scenarios

| Ticket | Scenario |
|---|---|
| HD-01 | Account locked |
| HD-02 | Forgotten password |
| HD-03 | Mac FileVault recovery key |
| HD-04 | Windows BitLocker recovery |
| HD-05 | Wi-Fi connected without internet |
| HD-06 | Application access request |
| HD-07 | Email not syncing |
| HD-08 | Suspicious email clicked |
| HD-09 | Printer not printing |
| HD-10 | Repeat account lockout |

## 🚦 Priority Levels

| Priority | Meaning | Target / Handling |
|---|---|---|
| **P1** | User blocked or security risk | Target first response: 30 minutes |
| **P2** | Work affected, partial workaround available | Prioritize after P1 |
| **P3** | Routine request | Handle through normal queue |

## 🔍 Support Workflow

1. **Understand the issue** — review the reported symptom and gather relevant details.
2. **Set priority** — assess urgency and potential security impact.
3. **Troubleshoot** — follow the documented checks and resolution steps.
4. **Verify** — confirm whether the issue is resolved.
5. **Escalate when needed** — document findings and pass unresolved issues to the appropriate team.

## 🛡️ Security & Support Practices

- Verify the user's identity before making account changes.
- Never record passwords, recovery keys, or sensitive personal data in a ticket.
- Treat suspicious email clicks as potential security incidents and follow the documented escalation path.
- Record troubleshooting steps clearly so another support technician can continue the investigation.

## 🗂️ Repository Structure

```text
it-helpdesk-practice/
├── tickets/
│   ├── HD-01.md
│   ├── HD-02.md
│   ├── HD-03.md
│   ├── HD-04.md
│   ├── HD-05.md
│   ├── HD-06.md
│   ├── HD-07.md
│   ├── HD-08.md
│   ├── HD-09.md
│   └── HD-10.md
├── tickets.csv
├── patterns.py
└── README.md
```

## ▶️ Run the Python Script

Make sure Python 3 is installed, then run the following command from the repository directory:

```bash
python3 patterns.py
```

On Windows, you can also use:

```powershell
python patterns.py
```

The script counts tickets by category to help identify recurring issue patterns.

## 🎯 Skills Demonstrated

- IT help desk fundamentals and ticket documentation
- Incident prioritization and escalation
- Basic Windows and macOS troubleshooting scenarios
- Account access and endpoint-security awareness
- Network, email, application, and printer troubleshooting
- Python basics and simple ticket data analysis

---

<div align="center">

**Built as an IT support practice project.**

[View the repository on GitHub](https://github.com/gungunmishra63/it-helpdesk-practice)

</div>
