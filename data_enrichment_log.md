# Data Enrichment Log

## Overview

This document records the additional data added to the Ethiopia Financial Inclusion dataset during Task 1: Data Exploration and Enrichment.

The dataset was enriched by adding one new policy event, two new observations from reliable sources, and one new impact link to improve financial inclusion forecasting.

---

## Added Event

**Record ID:** EVT_NEW_001

**Event:** Digital Ethiopia 2025 Strategy Launch

**Record Type:** Event

**Category:** Policy

**Date:** 2020-01-01

**Reason:** Added because Ethiopia's digital transformation strategy is expected to improve digital infrastructure, internet access, and financial inclusion.

**Source Name:** Ministry of Innovation and Technology

**Source URL:** https://www.mcit.gov.et/

**Confidence:** High

**Collected By:** Hawa Ebrahim Hamid

**Collection Date:** 2026-07-19

**Original Text:** "Digital Ethiopia 2025 is Ethiopia's national digital transformation strategy aimed at accelerating digital services and infrastructure."

---

## Added Observation 1

**Record ID:** OBS_NEW_001

**Indicator:** Telebirr Registered Users

**Record Type:** Observation

**Pillar:** Usage

**Value:** 58.61 million users

**Observation Date:** 2025-12-31

**Source Name:** Ethio Telecom Half-Year Business Performance Report

**Source URL:** https://www.ethiotelecom.et/ethio-telecom-2025-26-fiscal-year-first-half-year-business-performance-report/

**Confidence:** High

**Collected By:** Hawa Ebrahim Hamid

**Collection Date:** 2026-07-19

**Original Text:** "Telebirr service users reached 58.61 million."

**Reason:** Added to improve forecasting of digital financial service adoption and usage.

---

## Added Observation 2

**Record ID:** OBS_NEW_002

**Indicator:** Mobile Money Accounts

**Record Type:** Observation

**Pillar:** Access

**Value:** 90 million accounts

**Observation Date:** 2023-12-31

**Source Name:** World Bank

**Source URL:** https://thedocs.worldbank.org/

**Confidence:** High

**Collected By:** Hawa Ebrahim Hamid

**Collection Date:** 2026-07-19

**Original Text:** "As of December 2023, the number of mobile money accounts reached 90 million."

**Reason:** Added to strengthen the forecasting dataset with recent financial access statistics.

---

## Added Impact Link

**Record ID:** IMP_NEW_001

**Parent Event:** EVT_NEW_001

**Related Indicator:** ACC_4G_COV

**Record Type:** Impact Link

**Pillar:** Access

**Impact Direction:** Increase

**Impact Magnitude:** Medium

**Estimated Impact:** 10%

**Lag:** 24 months

**Evidence Basis:** Digital infrastructure investment improves connectivity and supports financial inclusion.

**Source URL:** https://www.mcit.gov.et/

**Confidence:** Medium

**Collected By:** Hawa Ebrahim Hamid

**Collection Date:** 2026-07-19

**Reason:** Added to model the expected positive relationship between digital transformation policies and 4G coverage expansion.

---

## Summary of Changes

| Record Type | Added |
|-------------|------:|
| Events | 1 |
| Observations | 2 |
| Impact Links | 1 |
| Total New Records | 4 |

These additions improve the dataset by incorporating recent policy initiatives, updated financial inclusion indicators, and modeled relationships that can support more accurate forecasting of Ethiopia's financial inclusion trends.
