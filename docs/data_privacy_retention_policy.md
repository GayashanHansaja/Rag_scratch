# NovaTech Systems — Customer Data Privacy & Retention Policy
**Document ID:** POL-SEC-2026-07  
**Effective Date:** March 15, 2026  
**Applies To:** Engineering, Product, Data Science, Support, and Legal Teams  

## 1. Data Classification Tiers
All data handled by NovaTech is categorized into four sensitivity tiers:
1. **Public:** Marketing materials, public documentation, published blog posts.
2. **Internal:** Internal wikis, org charts, non-sensitive operational metrics.
3. **Confidential:** Financial projections, vendor contracts, proprietary algorithms, source code.
4. **Restricted (PII/PHI):** Customer names, email addresses, national ID numbers, payment card details, authentication tokens, and health records.

## 2. Production Data Handling Rules
* **No Production PII in Lower Environments:** Copying raw production databases containing Restricted PII into local developer machines, staging environments, or QA test suites is strictly forbidden. Developers must use synthetic datasets or anonymized snapshots approved by the Data Governance team.
* **Data Minimization:** Applications must only collect and log user attributes strictly necessary for the documented feature functionality. Logging raw passwords, bearer tokens, or full credit card numbers in application logs (e.g., Datadog, CloudWatch) is a critical severity violation.

## 3. Data Retention & Deletion Schedules
Data must not be retained longer than necessary for business or legal obligations:
* **Application & Security Logs:** Retained in hot storage for **90 days** and archived in cold storage for **1 year**, after which they are permanently purged.
* **Customer Account Data:** Upon customer account closure or contract termination, all tenant databases and object storage buckets are soft-deleted immediately and permanently wiped within **30 calendar days**.
* **Right to Erasure (DSAR):** Data Subject Access Requests or deletion requests under GDPR, CCPA, or Sri Lanka PDPA must be routed to `privacy@novatech.example` and fulfilled within **15 business days**.