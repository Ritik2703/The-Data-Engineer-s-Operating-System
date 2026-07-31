# ATS-Friendly Resume Template for Data Engineers

## Format Rules (before content)
- 1 page if <5 years experience, max 2 pages beyond that
- No tables, no columns, no graphics/icons — ATS parsers often mangle these into garbage text
- Standard section headers: `Summary`, `Skills`, `Experience`, `Projects`, `Education` — ATS looks for these exact keywords
- .docx or simple PDF (avoid heavily designed PDF templates from Canva-style tools — many don't parse cleanly)
- File name: `FirstName_LastName_DataEngineer.pdf`, not `Resume_final_v3.pdf`

## Section-by-Section

### 1. Header
Name, phone, email, LinkedIn, GitHub, city (no full address needed). Skip "Objective" — replace with Summary.

### 2. Summary (2-3 lines, not a paragraph essay)
```
Data Engineer with 3 years building batch and streaming pipelines processing 50M+ daily events
using Spark, Airflow, and AWS. Reduced pipeline runtime by 60% through partition and shuffle
optimization. Experienced in dbt-based transformation layers and production data quality frameworks.
```
Notice: specific numbers, specific tools, specific outcome — not "hardworking team player."

### 3. Skills (grouped, not a wall of 40 keywords)
```
Languages: Python, SQL
Big Data: Spark, Kafka
Orchestration: Airflow
Cloud: AWS (S3, Glue, EMR, Redshift, Lambda)
Warehouse/Transform: Snowflake, dbt
Other: Docker, Git, CI/CD
```

### 4. Experience (reverse chronological, bullets not paragraphs)
```
Data Engineer | Company Name | Jan 2023 - Present
- Built an incremental ingestion pipeline processing 10M+ daily order events, reducing
  processing time from 4 hours to 45 minutes via partition pruning and broadcast joins
- Designed a metadata-driven ETL framework that reduced new-source onboarding from 2 weeks to 2 days
- Implemented data quality checks catching 15+ schema drift incidents before reaching production BI
```
3-5 bullets per role, each following the formula in `02-bullet-point-formulas.md`.

### 5. Projects (critical if you have <2 years experience or are switching careers)
```
Netflix-Style Viewing Analytics Pipeline | github.com/you/repo
- Built an end-to-end Spark + Airflow pipeline processing simulated 5000+ daily viewing events
- Implemented skew handling via salting for a viral-content scenario, cutting the slowest task's
  runtime by ~70%
- Added data quality gates (dedup, schema validation, quarantine) preventing bad data from reaching
  the warehouse layer
```

### 6. Education
Degree, institution, year. GPA only if strong and you're <2 years out of school.

## What to Leave Out
- Objective statements ("Seeking a challenging role...")
- Irrelevant hobbies/personal details
- Every tool you've ever touched once — list what you can actually discuss in an interview
- References ("available upon request" is assumed, don't waste space)


---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "A ship in harbor is safe, but that is not what ships are built for." — Swami Vivekananda</sub>
