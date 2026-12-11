---
layout: wiki
title: "Agent Ops"
summary: "Agent Ops covers orchestration, guardrails, data lineage, deployment risks, and monitoring for AI agents in production."
related:
  - Agent Engineering
  - Multi-Agent Systems
  - LLMOps
  - LLM Production Patterns
  - LLM Evaluation Workflows
  - Model Monitoring
  - MLOps
  - AI Engineering
  - Responsible AI and Governance
  - AI Red Teaming
---

Agent Ops covers monitoring and evaluation for deployed AI agents. It also
covers governance and operations. It applies [[MLOps]] habits to LLM-backed
systems that plan and call tools. Those systems can route work to other agents
or take actions in user and business workflows.
[[cite:s23e07-understanding-ai-engineer-role=>Understanding the AI Engineer Role]]

The topic sits inside [[Agent Engineering]] and next to [[LLMOps]]. LLMOps
covers the broader production layer for LLM systems. Agent Ops narrows the
focus to autonomous tool use and orchestration. It also covers data lineage,
human escalation, tenant-specific guardrails, and production feedback for
actions.

## Orchestration and Services

Agents create an orchestration problem beyond a single model call. The system
has to decide when to invoke tools and how to pass work to sub-agents or other
models. Evaluation output then needs to feed back into changes in the agent. [[cite:s23e07-understanding-ai-engineer-role=>Understanding the AI Engineer Role]]

Framework depth matters more than tool sampling at the learning stage. One
discussion recommends starting with one known orchestration tool, developing
depth, and only then comparing alternatives for a specific use case. [[cite:s23e07-understanding-ai-engineer-role=>Understanding the AI Engineer Role]]

[[person:dewangsultania=>Dewang Sultania]] treats the model service as the heart
of an AI platform. A team building from scratch should build it first, because
the session, data and workflow services all depend on what goes into and comes out
of the model.[[cite:s25e07-building-ai-platform-memory-tools-guardrails-observability-production-agent@06:19=>Model Service First]]
The session service then decides which chat history, tools and context reach the
model in a given turn.[[cite:s25e07-building-ai-platform-memory-tools-guardrails-observability-production-agent@06:57=>Session Service]]
He also places the orchestrator inside the platform, as the user-facing layer that
connects those components through a standard SDK rather than wiring each agent by
hand.[[cite:s25e07-building-ai-platform-memory-tools-guardrails-observability-production-agent@07:35=>Orchestrator as Platform Layer]]

The orchestration choice is also a build-versus-buy question. Sultania says larger
enterprises often build to avoid vendor lock-in, while a first application usually
justifies buying. Even there, abstractions built around frameworks such as
Pydantic AI or LangGraph are common.[[cite:s25e07-building-ai-platform-memory-tools-guardrails-observability-production-agent@09:16=>Build Versus Buy]]
Grigorev recommends implementing the tool-calling loop by hand at least once,
because one user request becomes many model calls, and Sultania agrees that this
knowledge helps platform teams judge vendors.[[cite:s25e07-building-ai-platform-memory-tools-guardrails-observability-production-agent@10:07=>Implement the Tool Loop Once]][[cite:s25e07-building-ai-platform-memory-tools-guardrails-observability-production-agent@10:41=>Judging Vendors]]

Ranjitha Kulkarni gives the production version of that tradeoff. Teams can
build agent orchestration directly, or they can use libraries and SDKs. The choice
should follow the workflow's integration and testing needs.

LangChain and OpenAI Agents SDK sit in that operating decision. So do
smolagents and MCP-style tool protocols. They belong with the broader
[[llm-tools=>LLM Tools for Real Products]] stack, not in a separate tooling
debate.
[[cite:building-agentic-ai-engineering-tooling-retrieval-evaluation@44:08=>Agent tooling]]
[[cite:building-agentic-ai-engineering-tooling-retrieval-evaluation@48:00=>Tool protocols]]
MCP helps standardize how tools are exposed to an agent, while a marketplace is
a higher-level product surface for reusable agents. Operations teams still have
to decide which tools and agents are trusted in each workflow.

Infrastructure can look familiar because an agent may be a service that talks
to an LLM inference service. CPU and GPU workloads may run as separate services.
Customer replicas can be configured independently. Kubernetes is discussed as a
reasonable deployment layer when the organization already uses it. Agents still
need service management, replication, and machine coordination. [[cite:s23e03-future-of-ai-agents=>The Future of AI Agents]]

Workshop recordings add the telemetry and identity layer: Snowplow trackers
capture agent steps, tool calls, token usage, and completions into the same
event dataset as client-side web
analytics,[[event:A2nMgZWyza8=>Tracking and personalizing AI agents with Snowplow and the Vercel AI SDK]]
and a dltHub workshop ingests local session metadata from coding agents like
Claude Code, Codex, and Copilot into a token-usage
dashboard.[[event:A0LmmZf-ggM=>Ingesting Agent Traces with dlthub]]

When teams split CPU services from GPU inference and manage customer-specific
capacity, Agent Ops also needs
[[ai-infrastructure-cost-and-ownership=>AI infrastructure cost and ownership]]
discipline.

## Guardrails and Data Lineage

Agent Ops adds governance because an agent can move data or call sensitive
tools. Guardrails, auditability, retention, and data lineage become operating
requirements when an agent processes user data. They also matter when an agent
sends data to another agent, writes it to a database, or sends it to an offline
workflow. [[cite:s23e03-future-of-ai-agents@30:26=>The Future of AI Agents]]

Action guardrails set boundaries around tool calls. An airline support agent
might handle routine booking questions but route high-value refunds to a human
queue. A payment workflow might require guardrails around a Stripe API call,
plus red-team tests for adverse scenarios before deployment. [[cite:s23e03-future-of-ai-agents=>The Future of AI Agents]]

These concerns connect Agent Ops to [[Responsible AI and Governance]] and
[[AI Red Teaming]] because the operating question covers more than answer
quality. It also covers authorized actions and explainable data paths.

The chatbot version of the same boundary starts before tool use. Prompt
injection and retrieval leakage can expose hidden content even when the system
doesn't take an external action. [[Prompt Injection and Chatbot Risk Management]]
covers that narrower assistant risk surface.[[cite:generative-ai-chatbots-in-production-security=>Hardening Generative AI Chatbots]]

## Evaluation and Human Labels

Agent evaluation needs system-specific datasets. Public model benchmarks test
model capability, but agents need examples that represent real users and
expected tool behavior. The examples also need to represent the product's goal.
For a calendar assistant, tests can mock external tools and run integration
checks. They can assert that a valid invite was created instead of demanding one
exact reasoning path. [[cite:building-agentic-ai-engineering-tooling-retrieval-evaluation=>Building Agentic AI Systems]]

Multi-tenant systems repeat this work per customer. Each tenant may need
its own golden dataset, pass thresholds, red-team cases, and human-labeling
budget because data can't always be pooled across customers. [[cite:s23e03-future-of-ai-agents@43:30=>The Future of AI Agents]]

LLM-as-judge can scale evaluation, but it doesn't remove the need for human
labels. Human labels calibrate the judge, and production samples detect gaps.
Ongoing human checks protect against judge drift or bias being replicated in
production. [[cite:s23e03-future-of-ai-agents@50:18=>The Future of AI Agents]]

Sultania expects the platform to own the eval loop. Teams append to a shared eval
set, run it on each deployment through smoke or integration tests, report a score,
and gate deployment on that score. Each team still supplies the inputs, outputs
and queries its agent should handle.[[cite:s25e07-building-ai-platform-memory-tools-guardrails-observability-production-agent@28:38=>Platform-Owned Eval Loop]]
He compares evals to CI/CD for models. Every production failure becomes a test
case, and without that loop a team has no real release gate.[[cite:s25e07-building-ai-platform-memory-tools-guardrails-observability-production-agent@22:58=>Production Failures as Tests]]
Eval sets also need versions. When a new user cohort exposes failures, the earlier
set stays as the baseline, and the new cohort becomes a new version. A fix for the
new cohort is then checked against the earlier results too.[[cite:s25e07-building-ai-platform-memory-tools-guardrails-observability-production-agent@56:32=>Versioned Eval Sets]][[cite:s25e07-building-ai-platform-memory-tools-guardrails-observability-production-agent@57:20=>Regression Against the Old Version]]

## Monitoring and Feedback

Agent monitoring needs traces, prompts, tool calls, and outcome feedback. The
agent-specific question is whether the system chose allowed tools, passed valid
parameters, respected permissions, and completed the task. Arize Phoenix appears
as one example for monitoring LLM communication and prompts. Braintrust,
Logfire, LangSmith, and LangFuse place observability tools inside nearby LLMOps
trace and evaluation discussions. The feedback-and-evaluation bridge from games
to agent workflows is
covered in [[game-ai-to-llm-agents=>Game AI to LLM Agents]].
[[cite:from-game-ai-to-modern-ai-agents=>From Game AI to LLM Agents]]
[[cite:s23e01-ai-engineering-skill-stack-agents-llmops-and-how-to-ship-ai-products=>AI Engineering Skill Stack]]

Production agent feedback includes explicit signals such as thumbs up or down.
It also includes implicit signals when users repeat queries or reframe
questions. Frustration and "why did it do that?" messages identify missing
cases too.

Tool calls need their own timing and count data. [[person:suhassuresha=>Suhas Suresha]]
describes coding agents that keep calling tools for up to thirty minutes. Per-call
traces show which tools run longest and how often one is invoked per query. A
tool that takes a minute and gets called twenty times is the first optimization
target, and its description may need rewriting.[[cite:s25e06-building-ai-platform-sdk-design-model-routing-vector-search-evals@36:01=>Building an AI Platform]][[cite:s25e06-building-ai-platform-sdk-design-model-routing-vector-search-evals@36:19=>Building an AI Platform]]
Paid external tools belong in the same trace, since an MCP server that charges
per use adds to the cost of each run.[[cite:s25e06-building-ai-platform-sdk-design-model-routing-vector-search-evals@48:10=>Building an AI Platform]]

A successful HTTP response does not show that an AI feature helped. Suresha
argues that teams should sample production requests and score them with
automated or human scorers. Because traces already exist, the sampled runs can
show whether the model actually answered the user, and the failures feed
back into prompt, provider, or orchestration changes.[[cite:s25e06-building-ai-platform-sdk-design-model-routing-vector-search-evals@38:21=>Building an AI Platform]][[cite:s25e06-building-ai-platform-sdk-design-model-routing-vector-search-evals@40:14=>Building an AI Platform]]

Those gaps can become evaluation examples, synthetic data, human-labeled data,
or fine-tuning inputs. [[cite:s23e03-future-of-ai-agents=>The Future of AI Agents]]

Debuggable MVPs matter because agent failures are hard to infer from final
answers alone. Early traces and function-call logs show what happened before
teams add more tools or autonomy.
[[cite:practical-llm-engineering-and-rag=>Practical LLM Engineering and RAG]]
[[LLMOps]] owns the broader trace and release discipline around those records.

Conference and R&D work around AI observability reinforces the same operating
point. Teams need visibility into AI behavior before they can improve or trust
the system. That places observability close to agent traces, evaluation
datasets, and production feedback loops.
[[cite:s23e09-starting-data-conference-data-makers-fest-story=>Data Makers Fest]]

The Data Makers Fest discussion frames AI observability as a central platform
for workflows, chatbots, models, and auditability. It also covers issue
creation when a chatbot doesn't behave as expected. That makes observability an
operating layer for agents and GenAI systems, not only a dashboard after
deployment.
[[cite:s23e09-starting-data-conference-data-makers-fest-story@14:03=>AI Observability R&D]]

## Operating Decisions, Not Only Prompts

General LLMOps can operate a fixed prompt, RAG pipeline, or model endpoint.
Agent Ops has to operate decisions. The production surface includes tool choice,
data-source access, escalation behavior, and whether the final outcome satisfied
the task.
[[cite:building-agentic-ai-engineering-tooling-retrieval-evaluation=>Agentic AI Engineering]]

That changes the reliability model. Tests need to cover tool availability,
parameters, permissions, and goal completion. Monitoring needs to preserve
intermediate steps. Governance needs to explain data movement and action
boundaries. Feedback needs to update both the model-facing evaluation set and
the workflow rules around the agent.
[[cite:production-ready-ai-engineering=>Production AI Engineering]][[cite:s23e09-starting-data-conference-data-makers-fest-story@14:03=>AI Observability R&D]]

In Madhu Gurramkonda's deployment, when the LLM judge blocked a user-facing
response, it notified an internal agent stack. Its on-call agent first checked
upstream pipelines, data receipt, and pending changes; it then filed a ticket
with an upstream team or alerted human on-call. Madhu described the human as
responding to agent requests after these first checks.[[cite:s26e02-from-ad-hoc-sql-to-ai-agents@32:33=>From Ad-Hoc SQL to AI Agents]][[cite:s26e02-from-ad-hoc-sql-to-ai-agents@49:32=>From Ad-Hoc SQL to AI Agents]][[cite:s26e02-from-ad-hoc-sql-to-ai-agents@50:27=>From Ad-Hoc SQL to AI Agents]]

Attention is an operating constraint too. When many agents run in parallel, the
operator becomes the bottleneck. [[person:pauldomanski=>Paul Domanski]] built an inbox
that surfaces only the agents needing a response, because with fast parallel work he
lost track of what each agent was doing.[[cite:s25e03-running-company-on-multi-agent-dispatch-system@05:18=>Running a Company on a Multi Agent Dispatch System]]
The same builder turns a code audit into a measuring stick. Findings are queued for
agents to clear, and a daily report tracks progress toward the audit score. The
operator watches that trend rather than each individual change.[[cite:s25e03-running-company-on-multi-agent-dispatch-system@48:30=>Running a Company on a Multi Agent Dispatch System]]
Before adopting an outside idea, he checks its blast radius, meaning whether it could
break the whole estate, and asks for a cautious version when it could.[[cite:s25e03-running-company-on-multi-agent-dispatch-system@36:37=>Running a Company on a Multi Agent Dispatch System]]

The operating model itself is shifting. A webinar from a long-tenured data
engineer argues agents are becoming the primary data consumers — machine
identities already outnumber human ones by more than 100 to 1 — and covers
on-behalf-of token access for
agents.[[event:CE0K9ErBqsI=>The Agentic Shift in Data Engineering]]
A companion webinar maps the transition from human-in-the-loop to
agent-in-the-loop systems, including where human supervision still has to
stay.[[event:HwCR59VuYn4=>From Human-in-the-Loop to Agent-in-the-Loop]]

## Related Pages

Useful follow-up pages:

- [[Agent Engineering]]
- [[Multi-Agent Systems]]
- [[LLMOps]]
- [[LLM Production Patterns]]
- [[LLM Evaluation Workflows]]
- [[MLOps]]
- [[Model Monitoring]]
- [[Responsible AI and Governance]]
- [[AI Red Teaming]]
