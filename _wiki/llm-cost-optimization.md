---
layout: wiki
title: "LLM Cost Optimization"
summary: "Token optimization, prompt compression, prompt caching, model size tradeoffs, and cost-aware engineering for production LLM systems."
related:
  - AI Infrastructure Cost and Ownership
  - LLM Production Patterns
  - LLM Deployment
  - Prompt Engineering
  - Context Engineering
  - Retrieval-Augmented Generation
  - AI Engineering
---

LLM cost optimization covers the engineering techniques that reduce the expense
of running language models in production. It includes token optimization, prompt
compression, prompt caching, and model size selection. It also includes the
broader discipline of cost-aware platform design. As LLM usage scales, cost
becomes a competitive differentiator rather than just a budget concern.

Prompt evaluation, cost tradeoffs, prompt compression, and prompt caching are
standard parts of production AI engineering. They sit alongside prompt testing as
model-efficiency tools.[[cite:production-ready-ai-engineering@30:00=>Production AI Engineering]][[cite:production-ready-ai-engineering@31:45=>Prompt caching]]

This topic connects to
[[ai-infrastructure-cost-and-ownership=>AI infrastructure cost and ownership]],
[[LLM Production Patterns]], and [[LLM Deployment]].

## Prompt Compression: Token Optimization

Prompt compression reduces the number of tokens sent to the model without losing
the instruction's meaning. Fewer tokens mean lower cost and faster response
times.[[cite:production-ready-ai-engineering@30:00=>Production AI Engineering]]

The connection to
[[Context Engineering]] is
direct: both disciplines focus on reducing noise in the prompt. Context
engineering frames this as improving model accuracy by removing irrelevant
information. Cost optimization frames the same reduction as cutting token
expense. The techniques overlap.

Giving a model too much context causes context rot, reducing precision and
relevance.[[cite:practical-llm-engineering-and-rag=>Practical LLM Engineering and RAG]]
The same principle applies to cost: excess context wastes tokens and
money while degrading output quality.

Cost-aware routing also starts by avoiding unnecessary model calls. Kim describes
using a cheaper classifier for easy safety cases and a more expensive judge only
for ambiguous requests. In another system, replacing a daily prediction job with
event- or change-based execution reduced calls; the same scheduling question
could have been asked of a cheaper classical model as well as an LLM.
[[cite:s24e06-how-to-build-ai-that-actually-ships-in-production@36:32=>Routing Hard Cases to an LLM Judge]][[cite:s24e06-how-to-build-ai-that-actually-ships-in-production@45:49=>Event-Based AI Scheduling]]

RAG cost is mostly a context-budget problem. In the agent-engineering
discussion, Ranjitha Kulkarni argues that large context windows don't remove the
need to reduce noisy retrieval results. Latency, cost, and
garbage-in/garbage-out all worsen when the system sends too much irrelevant
context to the model.[[cite:building-agentic-ai-engineering-tooling-retrieval-evaluation@30:27=>Agentic AI Engineering]]
That connects [[retrieval-augmented-generation=>RAG]] and
[[context-engineering=>context engineering]] directly to cost optimization.
Retrieve enough evidence to answer well, but not so much that every request pays
to process a bloated prompt.

## Prompt Caching and Model Efficiency

Prompt [[caching]] reuses previously computed attention states for repeated prompt
prefixes, reducing both latency and cost. Claude's caching mechanism is one
implementation.[[cite:production-ready-ai-engineering@31:45=>Production AI Engineering]]
This is especially valuable for agents and multi-turn systems
where the same system prompt or context is sent repeatedly.

Use [[caching]] for reuse across production systems. LLM prompt caching is more
specific: it caches the model's internal computation, not
just the final output. This makes it relevant for systems that send long, stable
prompts with varying user queries appended.

## Latency and Cost Tradeoffs

Open-source models that teams self-host on smaller GPUs or CPUs can be much
faster than API calls. API models are fast because they run on expensive
hardware. Teams that self-host models on comparable hardware can match or exceed that
speed at lower cost.[[cite:deploying-llms-in-production-fine-tuning-retrieval-open-source-api=>Deploying LLMs in Production]]

The tradeoff depends on the system's maturity, so API speed and ease of use win
during prototyping. Once the business case is proven, migrating to open-source
models reduces both cost and latency. The migration requires more engineering
effort, but tools like TitanML's Takeoff server and other inference servers make
it easier.

The self-hosting decision should be staged, not ideological. Meryem Arik frames
APIs as the fastest path to an MVP. Open-source deployment becomes more
attractive once teams care about long-term scalability, privacy, and
performance.[[cite:deploying-llms-in-production-fine-tuning-retrieval-open-source-api@52:57=>Deploying LLMs in Production]]
That makes [[llm-deployment=>LLM deployment]] a cost decision about maturity.
Avoid operating inference infrastructure before the workload proves it needs
control over price, latency, or data.

High-volume enterprises can fine-tune smaller models.[[cite:s23e03-future-of-ai-agents=>The Future of AI Agents]]
They trade ML
staffing and infrastructure for lower cost, lower latency, and better task fit.
Small or generic workloads can stay on standard APIs. The switch has to justify
ML engineers, infrastructure, and evaluation work.
That threshold links LLM cost optimization to
[[model-optimization=>Model Optimization]] and
[[LLM Production Patterns]] rather than only prompt-level token reduction.
Aditya Gautam's fine-tuning-versus-API discussion makes the same threshold an
ROI gate, not a preference for one technique.[[cite:s23e03-future-of-ai-agents@24:58=>The Future of AI Agents]]

Model version changes should be treated as experiments, not automatic upgrades.
Kim recommends measuring customer feedback, engagement, and safety before
deciding that a newer or larger model is worth its cost. A cheaper model can be
the right choice when the task-specific evaluation remains acceptable.
[[cite:s24e06-how-to-build-ai-that-actually-ships-in-production@40:12=>Cheaper Models for Routine Work]][[cite:s24e06-how-to-build-ai-that-actually-ships-in-production@48:35=>Measure Before Changing Models]]

Routing is another cost lever. A classifier can decide whether a request needs a
large model at all, and it can send most traffic to a cheaper path. [[person:migueloteropedrido=>Miguel Otero Pedrido]]
describes starting with an off-the-shelf decision model to reach production
quickly, then logging its predictions and training a small BERT-style classifier
on those labels. At high request volume, a specialized model optimized in a
Rust-based framework can cut costs heavily compared with calling a large model
for each request.[[cite:s25e08-navigating-the-maze-of-production-machine-learning@49:59=>Semantic Routing Cost]]
His general pattern is to let a foundation model supply answers that would
otherwise need manual annotation from day one, then distill that behavior into an
in-house model.[[cite:s25e08-navigating-the-maze-of-production-machine-learning@60:44=>Distilling Routing Labels]]

Groq as a low-latency provider offers 1-2 second response times compared to 4-5
seconds for GPT-4.[[cite:from-game-ai-to-modern-ai-agents=>From Game AI to LLM Agents]]
Latency directly affects cost because longer inference times consume more compute
resources and limit throughput.

## The Competitive Advantage of Cost-Aware Engineering

Being cost aware gives engineers "a big competitive advantage," especially when
cloud bills skyrocket because teams lack cost awareness. Teams may assume cloud
and storage are cheap, then learn they aren't as cheap as expected.[[cite:s23e06-data-engineer-career-in-2026-roles-specializations-and-what-companies-look-for=>Data Engineer Career in 2026]]

The opposite failure is overengineering, where companies build "behemoth
platforms" before they need them. Teams in that example prepare for real time,
batch, and a lakehouse. Then they use the platform only to ingest CSVs. For LLM
cost optimization, teams should match the model and infrastructure to the actual
need, not the aspirational one.

Cost awareness also affects hiring, where candidates who proactively built
something to reduce cost stand out.

Cost optimization also needs ownership mechanics. In the FinOps discussion, Eddy
Zulkifly ties cloud cost control to team accountability and regular reviews. He
also recommends tagging and usage-based architectures instead of fixed
assets.[[cite:finops-for-data-engineers@40:22=>FinOps for Data Engineers]]

For LLM systems, the same habit connects [[finops-for-data-engineers=>FinOps]]
with [[ai-infrastructure-cost-and-ownership=>AI infrastructure ownership]]. Track
product and team spend first. Then separate prompt, retrieval, and evaluation
costs before optimizing the model layer.

## Spend Guardrails for AI Features

AI features make bills hard to predict, because cost depends on how users and
their agents call the feature rather than on a fixed plan. [[person:ianvanagas=>Ian Vanagas]]
describes one AI cost that doubled overnight, from $5K to $10K, and a setup
wizard with thousands of monthly runs at about $7 each, where the volume adds up
quickly.[[cite:s26e01-the-real-cost-of-a-useful-ai-feature@14:27=>The Real Cost of a Useful AI Feature]][[cite:s26e01-the-real-cost-of-a-useful-ai-feature@14:54=>The Real Cost of a Useful AI Feature]]

The first guardrail is observability from the start. Vanagas describes an AI
observability layer that captures traces, costs, tokens, and latency
automatically, with alerts on top. He recalls PostHog wishing it had this when it
built its first AI features, because the logs did not connect to cost
data.[[cite:s26e01-the-real-cost-of-a-useful-ai-feature@21:02=>The Real Cost of a Useful AI Feature]][[cite:s26e01-the-real-cost-of-a-useful-ai-feature@22:13=>The Real Cost of a Useful AI Feature]]
With that data, a team can measure cost per user and cost per session, then
compare them with conversion rates and tune the spend.[[cite:s26e01-the-real-cost-of-a-useful-ai-feature@37:05=>The Real Cost of a Useful AI Feature]]

Limits come next. Vanagas says PostHog sets rate limits and billing limits on
some AI features, and that a spend limit with the model provider gives a team a
known ceiling on what the feature can cost.[[cite:s26e01-the-real-cost-of-a-useful-ai-feature@16:37=>The Real Cost of a Useful AI Feature]][[cite:s26e01-the-real-cost-of-a-useful-ai-feature@37:05=>The Real Cost of a Useful AI Feature]]
The limit has to cover the whole usage meter. Vanagas notes that PostHog's accidental
overruns mostly came from captured events rather than AI calls, so an AI cap
alone would not have stopped them.[[cite:s26e01-the-real-cost-of-a-useful-ai-feature@19:08=>The Real Cost of a Useful AI Feature]]

Protecting the endpoints is the third guardrail. Vanagas names abuse as a cost
risk, because users will try to call an API to get arbitrary answers, and he
suggests cheaper models wherever they are good enough.[[cite:s26e01-the-real-cost-of-a-useful-ai-feature@34:46=>The Real Cost of a Useful AI Feature]]
PostHog's Slack integration routes each request through a decision model that
picks the model to use, so simple requests go to a cheaper model.[[cite:s26e01-the-real-cost-of-a-useful-ai-feature@35:38=>The Real Cost of a Useful AI Feature]]

Pricing is the part PostHog has not settled. Vanagas says the team is still
working out AI pricing, uses a 20% markup on AI tokens for now, and finds that
pricing by output fails when a one-line fix and a large pull request cost the
same to price.[[cite:s26e01-the-real-cost-of-a-useful-ai-feature@27:10=>The Real Cost of a Useful AI Feature]][[cite:s26e01-the-real-cost-of-a-useful-ai-feature@28:20=>The Real Cost of a Useful AI Feature]]
PostHog's plans cap AI spend at $5 and allow no overages, a rule he ties to how
quickly AI usage can run up a large bill.[[cite:s26e01-the-real-cost-of-a-useful-ai-feature@37:55=>The Real Cost of a Useful AI Feature]]

## Cost Considerations in Product Patterns

In the proprietary-versus-open-source decision, cost sits alongside latency, IP,
and data risk as a key trade-off.[[cite:practical-llm-use-cases-and-product-patterns=>Practical LLM Use Cases]]
For enterprise deployment, cost compounds at scale, making model choice and
optimization a product-level concern rather than only an engineering detail.

## A Worked Example: What One Workload Costs per Provider

Techniques only help once you can price a request. The cost of a request is its input tokens times the input price, plus its output tokens times the output price. Prices are quoted per million tokens. Take one workload and run it through four models: 10,000 requests a month with 4,000 input tokens and 1,000 output tokens in each. That's 40 million input tokens and 10 million output tokens a month.

| Model | Provider | Price per 1M tokens, input / output | Monthly cost for this workload |
| --- | --- | --- | --- |
| GPT-6 Luna | OpenAI | $0.10 / $0.50 | $9.00 |
| DeepSeek V4.1 Flash | DeepSeek | $0.14 / $0.42 | $9.80 |
| Claude Sonnet 5.5 | Anthropic | $2.00 / $10.00 | $180.00 |
| Claude Opus 5.5 | Anthropic | $4.00 / $20.00 | $360.00 |

Prices checked on 29 December 2026 against a published gateway pricing comparison that ran the same workload.

Two lessons fall out of the arithmetic. Output tokens dominate the bill on the larger models, because output costs five times the input price there. And the model choice moves the total by a factor of 40 on identical work. That's why routing and caching come before everything else on this page.

Prompt caching cuts the repeated part of the input. On Claude Sonnet 5.5 a cached read costs $0.10 per million tokens against $2.00 fresh. The saving on the cached share is about 95%.

Prompt caching as a cost lever is covered in [[cite:production-ready-ai-engineering@31:45=>Prompt caching]].

## Related Pages

Cost, deployment, and prompt-efficiency neighbors:

- [[ai-infrastructure-cost-and-ownership=>AI infrastructure cost and ownership]]
- [[LLM Production Patterns]]
- [[LLM Deployment]]
- [[Prompt Engineering]]
- [[Context Engineering]]
- [[Caching]]
- [[AI Engineering]]
