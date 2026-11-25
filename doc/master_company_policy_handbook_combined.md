# NovaTech Systems — Master Company Policy Handbook (2026 Edition)

> **Purpose:** Consolidated policy repository containing HR, Finance, IT Security, Legal, Operations, and Data Governance policies for NovaTech Systems.

---

## Document A: Leave & Remote Work Policy (`POL-HR-2026-01`)
* **Annual Leave:** 21 days/year after 6-month probation (accrues at 1.75 days/month). Up to 5 unused days carry over until March 31 of the next year. Notice: 48 hours for 1–2 days; 14 calendar days for 3+ consecutive days.
* **Sick Leave:** 14 days/year from Day 1. Medical certificate required for >2 consecutive working days or days adjacent to public holidays. Up to 30 additional days for inpatient hospitalization.
* **Hybrid Work:** 3 days in-office (Tue, Wed, Thu); Mon & Fri remote. Core hours: 10:00 AM – 4:00 PM local time.
* **Work-From-Anywhere:** Up to 15 working days/year after 1 year of service (requires 3 weeks' advance HR tax clearance).
* **Home-Office Stipend:** One-time LKR 45,000 (or $150 USD) upon passing probation.

---

## Document B: Expense Reimbursement & Travel Policy (`POL-FIN-2026-02`)
* **Submission Window:** Within 30 calendar days of transaction. Itemized receipts mandatory for expenses >$15 USD.
* **Flights & Hotels:** Economy Class for flights <5 hours (booked 14+ days ahead); Premium Economy for continuous flights >8 hours. Hotel caps: $180/night (Tier-1 cities: Tokyo, London, Singapore, NY) and $110/night (other cities).
* **Meals & Entertainment:** Overnight travel per diem: $60/day (Tier-1) and $35/day (other), excluding alcohol. Client dinners >$150 USD require prior manager approval and attendee list.
* **Learning Stipend:** $500 USD/year for courses, books, or certifications (reimbursed upon completion certificate).

---

## Document C: Information Security & Acceptable Use Policy (`POL-IT-2026-04`)
* **Authentication:** Minimum 14-character passwords; TOTP or hardware MFA required (SMS MFA prohibited); 5-minute workstation auto-lock.
* **Network & Devices:** NovaTech WireGuard VPN required for internal resources outside the office. Unencrypted public Wi-Fi prohibited without full-tunnel VPN. Unauthorized USB storage devices blocked at OS level.
* **Generative AI:** Strictly prohibited to paste customer PII, API keys, credentials, or proprietary source code into public AI tools. Only internal LLM gateway or zero-data-retention enterprise tools allowed.
* **Incident Reporting:** Report phishing, lost devices, or breaches to `security@novatech.example` within 1 hour of discovery.

---

## Document D: Performance Review & Promotion Policy (`POL-HR-2026-05`)
* **Cycles:** Mid-Year developmental check-in (July) and Annual review (January, determines merit increases/promotions). Cutoff date for January cycle eligibility is October 1.
* **Rating Scale:** 1 (Needs Improvement), 2 (Meets Expectations), 3 (Exceeds Expectations), 4 (Outstanding).
* **Promotions:** Requires 12 months in current band (6 months for Junior/Associate), rating of *Exceeds Expectations* or *Outstanding*, no active PIP, and 3 cross-functional peer reviews.
* **PIP:** 60-day structured Performance Improvement Plan for *Needs Improvement* ratings.

---

## Document E: Code of Conduct & Workplace Ethics (`POL-LEG-2026-01`)
* **Anti-Harassment:** Zero tolerance for discrimination or harassment across offices, Slack/Zoom, and events. Report to `people-ops@novatech.example`.
* **Conflicts of Interest:** Paid side work/moonlighting requires written Department Head and Legal approval. Open-source work allowed on personal time/devices without proprietary code. Direct reporting relationships between family/romantic partners must be disclosed to HR.
* **Anti-Bribery:** No cash/gift cards from vendors; gifts/meals must be <$50 USD. Zero gifts or hospitality to government officials without General Counsel pre-approval.

---

## Document F: Onboarding & Offboarding Policy (`POL-OPS-2026-03`)
* **Onboarding:** Background checks before Day 1; hardware shipped 5 business days early; mandatory Security, Privacy, and Anti-Harassment training within 14 calendar days.
* **Probation:** 6 months with check-ins at Day 30, 90, and 165. Notice period during probation is 2 weeks.
* **Resignation Notice:** 30 calendar days for Bands 1–3; 60 calendar days for Bands 4+. Unused annual leave is encashed in final settlement.
* **Offboarding:** IT revokes access at 5:00 PM on final day. Hardware must be returned on the last day (or within 5 business days via prepaid courier for remote staff) before final settlement release.

---

## Document G: Customer Data Privacy & Retention Policy (`POL-SEC-2026-07`)
* **Data Tiers:** Public, Internal, Confidential, Restricted (PII/PHI).
* **Production Rules:** Raw production PII is banned in local/staging/QA environments (must use synthetic or anonymized data). Logging passwords, tokens, or credit card numbers is prohibited.
* **Retention:** Logs kept 90 days hot / 1 year cold. Closed customer accounts wiped within 30 calendar days. DSAR/erasure requests (`privacy@novatech.example`) fulfilled within 15 business days.