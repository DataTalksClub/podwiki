---
layout: article
tags: ["roadmap"]
title: "Data Engineer Roadmap"
keyword: "data engineer roadmap"
summary: "A free data engineering roadmap from Python and SQL to pipelines, orchestration, lakehouses, dbt, and a peer-reviewed final project."
related_wiki:
 - Modern Data Engineering Trends
 - Data Engineer Role
 - How to Become a Data Engineer With No Experience
 - Data Engineering Portfolio Projects
 - Data Engineering Certification
 - Data Engineering
 - Data Pipelines
 - Data Quality and Observability
 - DataOps
 - Modern Data Stack
 - Job Search
 - Career Transitions in Data
 - FinOps for Data Engineers
 - Data Analyst to Data Engineer
 - Data Scientist to Data Engineer
 - QA to ML and Data Engineering
 - DevOps to Data Engineering
 - Hire Data Engineers
 - Teaching
---

Follow the Data Engineering Zoomcamp path to build and operate an end-to-end data pipeline. Plan for 10 to 15 hours a week over the 12-week cohort (18 January to 12 April 2027), or work through the material at your own pace.

## Learning path

### Prerequisites

Spend a few sessions on the command line, basic Python, SQL (SELECT, JOIN and GROUP BY), and Git. No data engineering experience is required.

[Data Engineering Zoomcamp prerequisites](https://datatalks.club/docs/courses/data-engineering-zoomcamp/prerequisites/?utm_source=data-engineer-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=data-engineering)

[Set up your environment](https://datatalks.club/docs/courses/data-engineering-zoomcamp/environment-setup/?utm_source=data-engineer-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=data-engineering)

### Building data pipelines

In about two weeks, ingest data with Python and DuckDB, practice joins, aggregations and window functions, and load data from an API. Use Git and uv so someone else can reproduce the ingestion.

[Data Engineering Zoomcamp module 1: Building data pipelines](https://github.com/DataTalksClub/data-engineering-zoomcamp/tree/main/01-python-sql-ingestion?utm_source=data-engineer-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=data-engineering)

### Workflow orchestration

Spend about a week scheduling a pipeline in Kestra. Define tasks and dependencies, retry safely, backfill a missing month and debug a failed run.
[[cite:modern-data-pipelines-orchestration-ingestion-modeling=>Modern Data Pipeline Architecture]]

[Data Engineering Zoomcamp module 2: Workflow orchestration](https://github.com/DataTalksClub/data-engineering-zoomcamp/tree/main/02-workflow-orchestration?utm_source=data-engineer-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=data-engineering)

### Streaming (optional)

Branch off after orchestration. Set aside a workshop session to practice streaming with Kafka, Redpanda and PyFlink using the 2026 cohort materials.

[Data Engineering Zoomcamp streaming workshop](https://github.com/DataTalksClub/data-engineering-zoomcamp/tree/main/cohorts/2026/07-streaming/workshop?utm_source=data-engineer-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=data-engineering)

### Warehouses and lakehouses

Spend about a week comparing warehouses, lakes and lakehouses. Query Parquet, read query plans, examine object storage cost and access, and work with Iceberg tables, snapshots and catalogs.
[[cite:s25e05-decoding-open-lakehouse=>Decoding the Open Lakehouse]]

[Data Engineering Zoomcamp module 3: Warehouses and lakehouses](https://github.com/DataTalksClub/data-engineering-zoomcamp/tree/main/03-warehouses-lakehouses?utm_source=data-engineer-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=data-engineering)

### Analytics engineering

Spend about a week building dbt Core models with DuckDB. Work with facts and dimensions, sources, staging and marts, then add incremental models, data quality checks and contracts.

[Data Engineering Zoomcamp module 4: Analytics engineering](https://github.com/DataTalksClub/data-engineering-zoomcamp/tree/main/04-analytics-engineering?utm_source=data-engineer-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=data-engineering)

Go deeper with the [[analytics-engineering-roadmap=>analytics engineering roadmap]].

### AI data platform

Spend about a week building a Bruin pipeline and tracing assets through its lineage. Use an AI agent to diagnose a failed run, review its changes and publish trusted data for AI.

[Data Engineering Zoomcamp module 5: AI data platform](https://github.com/DataTalksClub/data-engineering-zoomcamp/tree/main/05-ai-data-platform?utm_source=data-engineer-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=data-engineering)

### Shipping and operating pipelines

Spend about a week packaging a job with Docker, testing a pull request in CI and deploying a scheduled job. Monitor the job and recover it after a failure.

[Data Engineering Zoomcamp module 6: Shipping and operating data pipelines](https://github.com/DataTalksClub/data-engineering-zoomcamp/tree/main/06-shipping-operating-pipelines?utm_source=data-engineer-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=data-engineering)

### Final project

Allow two to three weeks for an end-to-end pipeline and dashboard using a dataset you choose. During the cohort, submit your project for peer review.

[Data Engineering Zoomcamp project guide](https://datatalks.club/docs/courses/data-engineering-zoomcamp/project/?utm_source=data-engineer-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=data-engineering)

[Browse Data Engineering Zoomcamp projects](https://datatalks.club/courses/projects?course=de-zoomcamp&utm_source=data-engineer-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=data-engineering)

[Register for Data Engineering Zoomcamp](https://datatalks.club/courses/de-zoomcamp?utm_source=data-engineer-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=data-engineering#register)

## Frequently asked questions

### Where should I start?

Start with prerequisites if Python or SQL is new to you. If you already know both, start with Building data pipelines and use the setup guide to check your tools.

### What can I build?

For example, pull a month's taxi trips into DuckDB, schedule the load in Kestra, and publish a dashboard showing where and when demand peaks. Pick a different public dataset for your final project.

### Is the roadmap free?

Yes. You can follow the course materials at your own pace or register for the free live cohort. The cohort has shared deadlines and peer review.
[[cite:s23e06-data-engineer-career-in-2026-roles-specializations-and-what-companies-look-for=>Data Engineer Career in 2026]]

## Join Data Engineering Zoomcamp

[Register for Data Engineering Zoomcamp](https://datatalks.club/courses/de-zoomcamp?utm_source=data-engineer-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=data-engineering#register)

[Get the DataTalks.Club newsletter](https://datatalks.club/newsletter?utm_source=data-engineer-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=data-engineering)

## After this path

[Machine Learning Zoomcamp](https://datatalks.club/courses/ml-zoomcamp?utm_source=data-engineer-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=data-engineering) takes you through building machine learning models. [MLOps Zoomcamp](https://datatalks.club/courses/mlops-zoomcamp?utm_source=data-engineer-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=data-engineering) covers deploying and operating them.
