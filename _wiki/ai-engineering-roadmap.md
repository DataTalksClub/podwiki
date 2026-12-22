---
layout: article
tags: ["roadmap"]
title: "AI Engineering Roadmap"
keyword: "ai engineering roadmap"
summary: "A free AI engineer roadmap from agentic RAG and vector search through orchestration, evaluation, monitoring, and a capstone project."
related_wiki:
  - AI Engineering
  - AI Engineer Role
  - LLM Production Patterns
  - Retrieval-Augmented Generation
  - Agent Engineering
  - LLM Evaluation Workflows
  - Agent Ops
  - AI Infrastructure
  - MLOps
---

Follow the LLM Zoomcamp path from a first retrieval-augmented generation (RAG) app to a monitored AI system. Budget around 10 hours per week for the main modules and work through them at your own pace.

## Learning path

### Prerequisites

Set aside a session to check that you can work in Python and Git, run Docker locally, and access an LLM through a provider API key or a local setup. No machine learning background is required.

[LLM Zoomcamp prerequisites](https://datatalks.club/docs/courses/llm-zoomcamp/prerequisites/?utm_source=ai-engineering-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=ai-engineer)

[Set up your environment](https://datatalks.club/docs/courses/llm-zoomcamp/environment-setup/?utm_source=ai-engineering-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=ai-engineer)

### AI Hero (optional)

If LLMs are new to you, take this free seven-day crash course to build your first small agent before starting the main path.

[Start AI Hero at AI Shipping Labs](https://aishippinglabs.com/courses/aihero?utm_source=ai-engineering-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=ai-engineer)

### Agentic RAG

Spend about two weeks learning LLM and RAG fundamentals. Use minsearch for keyword retrieval, build prompts from retrieved context, then add function calls and an agent loop.
[[cite:s23e01-ai-engineering-skill-stack-agents-llmops-and-how-to-ship-ai-products=>AI Engineering Skill Stack]]

[LLM Zoomcamp module 1: Agentic RAG](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/01-agentic-rag?utm_source=ai-engineering-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=ai-engineer)

[Register for LLM Zoomcamp](https://datatalks.club/courses/llm-zoomcamp?utm_source=ai-engineering-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=ai-engineer#register)

### Vector search

Allow one to two weeks to build embeddings with sentence-transformers and search them with NumPy and minsearch. Try persistent search with sqlitesearch and PostgreSQL with pgvector.

[LLM Zoomcamp module 2: Vector search](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/02-vector-search?utm_source=ai-engineering-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=ai-engineer)

### AI orchestration

Spend about a week building RAG and agentic workflows in Kestra, including a multi-agent research flow. Look at cost, security and observability when a workflow runs in production.

[LLM Zoomcamp module 3: AI orchestration](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/03-orchestration?utm_source=ai-engineering-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=ai-engineer)

### Ingesting LLM traces (optional)

Set aside a workshop session after orchestration to collect LLM traces with dlt for analysis and debugging.

[LLM Zoomcamp dlt workshop](https://github.com/DataTalksClub/llm-zoomcamp/blob/main/cohorts/2026/workshops/dlt.md?utm_source=ai-engineering-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=ai-engineer)

### Evaluation

Spend about a week comparing offline and online evaluation. Generate ground truth with an LLM, measure retrieval with Hit Rate and MRR, judge answer quality and evaluate agent trajectories.
[[cite:s25e09-building-ai-evaluations-you-can-actually-trust=>Building AI Evaluations You Can Actually Trust]]

[LLM Zoomcamp module 4: Evaluation](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/04-evaluation?utm_source=ai-engineering-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=ai-engineer)

### Monitoring

Spend about a week deploying a RAG app in Streamlit with Docker Compose. Log conversations and feedback in PostgreSQL, run LLM-as-a-judge checks, and monitor the results in Grafana.

[LLM Zoomcamp module 5: Monitoring](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/05-monitoring?utm_source=ai-engineering-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=ai-engineer)

### Best practices (optional)

Spend a few sessions exploring hybrid search with Elasticsearch and reranking with Reciprocal Rank Fusion. This optional module was recorded in 2024.

[LLM Zoomcamp module 6: Best practices](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/06-best-practices?utm_source=ai-engineering-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=ai-engineer)

### Capstone project

Build an end-to-end RAG or agent application on your own knowledge base. Plan on two weeks to build and evaluate retrieval and answers, plus a week for peer review during a live cohort.

[LLM Zoomcamp project guide](https://datatalks.club/docs/courses/llm-zoomcamp/project/?utm_source=ai-engineering-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=ai-engineer)

[Optional fitness assistant project example](https://github.com/DataTalksClub/llm-zoomcamp/tree/main/07-project-example?utm_source=ai-engineering-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=ai-engineer)

## AI Engineering Buildcamp

Finished the free path and want live sessions and code review? Cohort 5 starts 25 January 2027. [Enroll on Maven](https://maven.com/alexey-grigorev/from-rag-to-agents?utm_source=ai-engineering-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=ai-engineer) for $1,799.

[AI Engineering Buildcamp (live cohort)](https://aishippinglabs.com/courses/ai-buildcamp?utm_source=ai-engineering-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=ai-engineer)

## DataTalks.Club Academy

Full time, live, funded by Bildungsgutschein once approval is in place.

[Explore the Academy](https://datatalks.club/academy/?utm_source=ai-engineering-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=ai-engineer) · [Get the syllabus by email](https://datatalks.club/academy/ai-engineering/?utm_source=ai-engineering-roadmap&utm_medium=wiki&utm_campaign=interactive-roadmap&utm_content=ai-engineer#syllabus)

## Frequently asked questions

### Do I need machine learning experience?

You can start with Python, Git and Docker. Use AI Hero if you want to build a small agent before diving into RAG. If you skip the Python refresher, still check that Docker and your model setup work.

### What can I build?

For example, build a fitness assistant that answers questions from a knowledge base, then test both the passages it retrieves and the answers it generates.

### Can I take LLM Zoomcamp now?

Yes. The free LLM Zoomcamp is available self-paced, and the registration form also lets you express interest in the next live cohort.
[[cite:s23e04-how-to-become-ai-engineer-after-career-break=>How to Become an AI Engineer After a Career Break]]
