---
layout: wiki
title: "LLM Evaluation Workflows"
summary: "Practical workflows for evaluating LLM and agent behavior before and after production."
related:
  - Evaluation
  - Retrieval-Augmented Generation
  - Annotation Quality Workflows
  - LLM Production Patterns
  - LLMOps
  - Agent Ops
---

Teams use LLM evaluation workflows before shipping prompts,
[[agent-engineering=>agents]], and AI product behavior. Evaluation is
engineering work where teams collect examples, define pass criteria, and review
failures. They then feed production behavior back into the next test set.
[[cite:practical-llm-engineering-and-rag=>Practical LLM Engineering and RAG]]
The same habit scales down for
[[ai-tools-for-personal-productivity=>AI tools for personal productivity]]:
keep a few known examples and review the output before trusting repeated AI
workflows.

LLM evaluation connects [[Evaluation]]
with [[LLM Production Patterns]],
[[retrieval-augmented-generation=>Retrieval-Augmented Generation]], and
[[Model Monitoring]]. It also connects to [[LLMOps]] and [[agent-ops=>Agent Ops]].

Identify what failed and what you need to change. The
fix may belong in prompting or data preparation. It may also belong in
retrieval, tool use, guardrails, or the product boundary. New production
failures then become future evaluation cases. For RAG-specific workflow details,
use
[[retrieval-augmented-generation=>Retrieval-Augmented Generation]].

Use [[llm-system-design-interview=>LLM system design interview]] framing when
the evaluation design has to become part of the architecture answer. The design
needs separate checks for retrieval and generation. It also needs checks for
tools, guardrails, and product outcomes.

## Evaluation Sets and Pass Criteria

An LLM evaluation workflow is a small production discipline. Teams collect
representative examples, define what a good answer or action looks like, and
run the system. They look at failures and keep the eval set fresh as the
product changes.

Generator-evaluator checks give teams one starting approach. Representative gold
tests should still be cheap enough to run often. Teams can eyeball early outputs
first. Later they can collect examples that cover real user tasks, expected
formats, and known failure modes.
[[cite:practical-llm-engineering-and-rag@13:56=>Generator-Evaluator Checks]]

Hugo Bowne-Anderson's generator-evaluator check fits products that already
create many outputs. Transcript summaries and structured content are examples.
One model or rule-based evaluator can check whether the generated output meets
the expected structure. The team still needs a gold set so the evaluator has
something concrete to match.
[[cite:practical-llm-engineering-and-rag@13:56=>Generator-Evaluator Checks]]

Generator-evaluator checks are useful when manual checking doesn't scale, but
they don't remove subject-matter review. The evaluator criteria need to name the
output properties that matter. Examples include timestamps, required fields,
citations, and task-specific correctness.

For structured insight generation, Aleksandr Kim describes first producing
candidates, reasoning about which candidates are significant, and then emitting
the final output. Logs made it possible to see why a candidate was included;
stakeholder feedback became automatic checks for missing values, insignificant
changes, and unsupported conclusions. This turns qualitative review into a
growing set of explicit evaluation rules.[[cite:s24e06-how-to-build-ai-that-actually-ships-in-production@26:48=>Structured Output and Guided Reasoning]][[cite:s24e06-how-to-build-ai-that-actually-ships-in-production@28:35=>Feedback as Evaluation Checks]]

The same work sits inside the AI engineer skill stack. Evaluation appears with
human review and correctness measurement, alongside validation sets, data
splits, and statistics.
[[cite:s23e01-ai-engineering-skill-stack-agents-llmops-and-how-to-ship-ai-products=>AI Engineering Skill Stack]]
Precision, recall, accuracy, and careful measurement still matter even when the
product uses generative models or agents.
[[cite:s23e07-understanding-ai-engineer-role=>Understanding the AI Engineer Role]]

Large eval sets slow iteration. Every prompt, retrieval change, or model change
becomes more expensive to check. Set size is a cost and coverage tradeoff. It
should be large enough to avoid overfitting to a few examples, but small enough
that teams actually run it.
[[cite:practical-llm-engineering-and-rag=>Practical LLM Engineering and RAG]]
When repeated prompt prefixes or stable context blocks drive cost instead of
quality, [[Caching]] belongs in the serving path rather than the eval set.

Representativeness matters more than raw count. Hugo's eval-set discussion ties
gold tests to cost and failure coverage. A small set can be useful when it
covers the product's common tasks and known edge cases. A larger set can still
miss the real failures if it only repeats easy examples.
[[cite:practical-llm-engineering-and-rag@23:00=>LLM Evaluation Sets]]

[[rag-vs-fine-tuning=>RAG vs Fine-Tuning]] covers decisions where evaluation
has to separate prompt or retrieval fixes from model-behavior changes through
fine-tuning.

## Cheap Checks Before LLM Judges

Practitioners differ most on what should judge the system and where to spend
money. A cost-aware approach uses simple assertions, structured output, regular
expressions, and string matching when the expected behavior is easy to check.
Cheaper models and spreadsheets can also keep iteration affordable. Save
LLM-as-judge calls for cases where deterministic checks are too brittle.
[[cite:practical-llm-engineering-and-rag=>Practical LLM Engineering and RAG]]

This keeps eval sets runnable. A representative set that runs during prompt,
retrieval, and model changes is more useful than a large set that waits until
after release.

In enterprise agent settings, teams make LLM judges more explicit. They use
golden datasets and pass thresholds. They also train judges against human
labels. Red teaming and guardrails belong in the same workflow.
[[cite:s23e03-future-of-ai-agents@50:18=>The Future of AI Agents]] Judges can be
biased, so teams must validate the judge instead of treating it as an oracle.

Safety evaluation can use a routing cascade. Kim describes combining benign and
malicious simulated requests with application prompts, classifying easy cases
with a cheaper model, and sending harder cases to an LLM judge. The arrangement
reduces expensive judge calls while concentrating review on ambiguous behavior.
[[cite:s24e06-how-to-build-ai-that-actually-ships-in-production@35:07=>Responsible AI Verification]][[cite:s24e06-how-to-build-ai-that-actually-ships-in-production@36:32=>Routing Hard Cases to an LLM Judge]]

When those human labels become reusable judge-training evidence,
teams need the guidebooks and agreement checks described in
[[annotation-quality-workflows=>Annotation Quality Workflows]]. Review queues
keep the labels from becoming another noisy evaluator.

One production translation workflow used a score sheet with separate dimensions
for spelling, accuracy, and natural language flow. Human language and domain
experts established the reference judgments, while an independent LLM judge
handled fast iteration; people still evaluated major version changes and
domain-specific edge cases. This makes the judge a scalable approximation of
human review, not a replacement for it.[[cite:s24e04-from-genai-pilots-to-production@27:41=>Evaluation Score Sheets]][[cite:s24e04-from-genai-pilots-to-production@29:55=>Human and LLM Evaluation]]

Multi-tenant products add another evaluation boundary because each customer can
have different data, policies, and pass thresholds. That pushes LLM evaluation
toward tenant-specific golden sets and [[agent-ops=>Agent Ops]] traces rather
than one global benchmark.[[cite:s23e03-future-of-ai-agents@43:30=>The Future of AI Agents]]

Madhu Gurramkonda describes an online judge for analytics queries that compares
generated joins with earlier human-written queries and checks results against
reference outputs, the underlying data, and deterministic reports or dashboards.
His team used a score out of ten with a pass threshold around eight or nine; a
blocked answer was logged for investigation. This is one team's implementation,
not a universal threshold.[[cite:s26e02-from-ad-hoc-sql-to-ai-agents@28:02=>From Ad-Hoc SQL to AI Agents]][[cite:s26e02-from-ad-hoc-sql-to-ai-agents@34:27=>From Ad-Hoc SQL to AI Agents]]

## Human Review and Failure Analysis

Human review is most useful when the team is learning the failure taxonomy.
Common failure types include unsupported answers and missing citations. Wrong
tone and unsafe advice also belong in the same review. So do stale knowledge,
broken formatting, and tool misuse.
[[cite:practical-llm-engineering-and-rag@26:43=>LLM Failure Analysis]]

Spreadsheet-style failure analysis lets teams categorize failures and rank the
largest error classes. That helps them avoid spending engineering time on minor
formatting when the major problem is retrieval quality.
[[cite:practical-llm-engineering-and-rag=>Practical LLM Engineering and RAG]]
Hugo's failure-analysis path treats error categories as product backlog input.
If the largest group is missing source material, the next change belongs in
chunking, retrieval, or indexing. If the largest group is bad formatting, a
schema or deterministic check may be enough.
[[cite:practical-llm-engineering-and-rag@26:43=>LLM Failure Analysis]]

This keeps [[Testing]] and [[Evaluation]] close together: tests catch repeatable
failures, while review discovers which failures matter.

Teams use automated checks to make that review repeatable. Deterministic checks
can validate JSON schema, exact fields, and required citations. They can also
check forbidden strings, SQL syntax, tool parameters, and regular expressions.

Other checks need semantic judgment, so the LLM-judge version raises a second
eval problem. Teams must compare automated judgments against human labels and
watch for judge bias.
[[cite:s23e03-future-of-ai-agents@50:18=>The Future of AI Agents]]
Teams are evaluating the judge in that comparison, but the human judgment
records still need annotation-quality controls before they become a gold set.

Judge alignment is incremental rather than perfect. Kozodoi recommends using
few-shot examples of human judgments to move an LLM judge toward the desired
criteria; the number and diversity of examples may matter more than a promise
of complete agreement.[[cite:s24e04-from-genai-pilots-to-production@33:07=>Judge Alignment]][[cite:s24e04-from-genai-pilots-to-production@33:23=>Few-Shot Judge Examples]]

Error analysis can also work on agent traces rather than single answers. Miguel
Otero Pedrido annotates a sample of traces, marking whether each one failed or
hallucinated, and then clusters the failures into groups that share a pattern.
Each group is represented by one paradigmatic trace, which keeps the evaluation
set small because every evaluated row costs money. He notes that the clustering
can use numeric signals such as hallucination scores or failed tool-call counts.
Hamel Husain called this approach "the revenge of the data scientist."[[cite:s25e08-navigating-the-maze-of-production-machine-learning@51:24=>Error Analysis of Agent Traces]][[cite:s25e08-navigating-the-maze-of-production-machine-learning@53:19=>Representative Trace per Cluster]][[cite:s25e08-navigating-the-maze-of-production-machine-learning@53:42=>Clustering Judge Signals]]

## Calibrating and Refreshing an LLM Judge

Tejas Kumar describes an eval as a fuzzy unit test. The output is
nondeterministic and the criteria go beyond regular expressions, but the job is
the same: catch behavior the team did not think to check.[[cite:s25e09-building-ai-evaluations-you-can-actually-trust@15:28=>Fuzzy Unit Tests]]
Word matching breaks down quickly, because a word such as "cannot" appears in
both refusals and permitted answers. A judge reads the response against policy
instead.[[cite:s25e09-building-ai-evaluations-you-can-actually-trust@18:54=>Word Matching Limits]]

Calibration starts with human labels. Kumar's recipe takes real traffic when a
product has it, or LLM-generated scenarios when it does not. A trusted reviewer
labels somewhere between thirty and a hundred samples. The judge is then scored
against those labels. The reviewers do not see the judge's verdict, because the
human labels are the standard the judge is measured against.[[cite:s25e09-building-ai-evaluations-you-can-actually-trust@24:35=>Golden Dataset Size]][[cite:s25e09-building-ai-evaluations-you-can-actually-trust@36:03=>Blind Human Labels]]

Kumar's target for judge-human agreement is about 85 percent. He ties that figure
to human consistency: a team of support agents agrees with itself at roughly
that rate, so a judge at that level is about as consistent as people are.[[cite:s25e09-building-ai-evaluations-you-can-actually-trust@24:35=>Agreement Target]]
Agreement that is too high is also a warning sign. A judge that matches every
labeled case has probably overfit those examples and will miss new ones.[[cite:s25e09-building-ai-evaluations-you-can-actually-trust@24:35=>Agreement Above Target]]
When agreement is low, the usual cause is missing policy or context. The fix is
more context in the judge prompt, or a judge that retrieves policy and past
results with tools.[[cite:s25e09-building-ai-evaluations-you-can-actually-trust@24:35=>Missing Judge Context]]

Severe cases are pinned into every run rather than weighted. A high-severity
slice must always pass, and a single failure there blocks the release. The rest
of the set is held to the agreed rate. Kumar's open-hand and closed-hand split
makes the same point: some cases can be disputed, but the judge should always
reject the closed-hand ones, such as adding a recovery email address to an
account on a customer's request.[[cite:s25e09-building-ai-evaluations-you-can-actually-trust@30:14=>Pinned Severe Cases]][[cite:s25e09-building-ai-evaluations-you-can-actually-trust@31:43=>Open-Hand and Closed-Hand Evals]]
Kumar also reports that gating CI/CD on judge runs has value. In his setup, the
build is red when agreement falls below 85 percent or rises above 95 percent.[[cite:s25e09-building-ai-evaluations-you-can-actually-trust@32:59=>Judge Gating in CI]]

Golden sets go stale as users and products change. For production use cases Kumar
suggests refreshing on a cycle of one to two weeks, depending on sensitivity. For
high-stakes support he suggests a rolling fourteen-to-twenty-eight-day window with
human re-review.
An alert can fire when the newest labeled sample is about a month old.[[cite:s25e09-building-ai-evaluations-you-can-actually-trust@28:51=>Refreshing the Golden Set]][[cite:s25e09-building-ai-evaluations-you-can-actually-trust@50:36=>Rolling Review Window]][[cite:s25e09-building-ai-evaluations-you-can-actually-trust@53:18=>Staleness Alert]]
A refresh can also push the metric down, because the new cases come from a
cohort the old set never covered. [[person:dewangsultania=>Dewang Sultania]]
recommends versioning eval sets. The earlier set keeps its metric, the new
cohort becomes a new version, and a fix for the new cases must not regress the
old set.[[cite:s25e07-building-ai-platform-memory-tools-guardrails-observability-production-agent@56:32=>Versioned Eval Sets]][[cite:s25e07-building-ai-platform-memory-tools-guardrails-observability-production-agent@57:20=>Regression Against the Old Version]]

The metrics answer different questions. Agreement with human reviewers measures
the judge. The agent is measured by its own outcome, such as customer
satisfaction or task completion. Kumar's argument is that a weak judge shows up
in both, and agreement falls first, so it works as an early warning.[[cite:s25e09-building-ai-evaluations-you-can-actually-trust@48:43=>Agreement Measures the Judge]][[cite:s25e09-building-ai-evaluations-you-can-actually-trust@49:16=>Judge Problems Show in Both Metrics]]

## Retrieval Boundaries

Teams should triage source-lookup failures without turning this page into the
RAG playbook. A bad answer can come from missing source documents or stale
indexes. Prompt wording, tool misuse, or a model that ignores available
evidence can cause the same symptom. Failure analysis asks whether the next fix
belongs in [[context-engineering=>context engineering]] or prompting. The fix
may also belong in model behavior, product policy, or the retrieval layer.
[[cite:practical-llm-engineering-and-rag=>Practical LLM Engineering and RAG]]

Use [[rag-evaluation-workflow=>RAG Evaluation Workflow]] for corpus setup,
ranking checks, source references, and review fields. Use
[[Production Search Evaluation]] when the problem is search quality rather than
answer behavior.
[[cite:modern-search-systems-vector-databases-llms-semantic-retrieval=>Modern Search Systems]]
LLM-specific evaluation still centers eval sets and judges. It also includes
human review, traces, guardrails, and production feedback.

## Agent and Tool Evaluation

Agent evaluation adds software behavior to answer quality. Public benchmarks
such as SQuAD evaluate model capability, not the deployed system.
[[cite:building-agentic-ai-engineering-tooling-retrieval-evaluation=>Building Agentic AI Systems]]
Teams therefore need custom datasets that represent user goals, tool
constraints, and product workflows.

For a live-data agent, build a small set of facts that can be checked against
the source system or dashboard, then rerun it after prompt or tool changes. For
a small website or blog, five or ten known answers can be a useful starting set;
the team still needs to choose the business question those facts answer.[[cite:s26e03-how-reliable-are-ai-agents-that-query-live-data@40:33=>How Reliable Are AI Agents That Query Live Data]][[cite:s26e03-how-reliable-are-ai-agents-that-query-live-data@42:02=>How Reliable Are AI Agents That Query Live Data]]

Verification can be layered by novelty and cost. A supervisor agent can review
new questions, while deterministic checks or links to the underlying sources
support cheaper verification; during initial setup, review every query and its
sources until the harness is reliable.[[cite:s26e03-how-reliable-are-ai-agents-that-query-live-data@43:26=>How Reliable Are AI Agents That Query Live Data]][[cite:s26e03-how-reliable-are-ai-agents-that-query-live-data@44:20=>How Reliable Are AI Agents That Query Live Data]]

Cross-source checks should include status and freshness, not only numeric
values. An apparent 100% direct-traffic result came from an unpublished article,
so analytics answers need to be checked against CMS publication state and dates
before they are treated as user behavior.[[cite:s26e03-how-reliable-are-ai-agents-that-query-live-data@54:24=>How Reliable Are AI Agents That Query Live Data]]

Agent testing is close to ordinary
[[testing]] and
[[orchestration]]. Teams can mock external tools, assert outputs, and check tool
names and parameters. They still keep integration tests for the real systems.

A calendar-agent example shows why outcome assertions matter more than exact
trace matching. Several valid action paths can create the same correct invite.
[[cite:building-agentic-ai-engineering-tooling-retrieval-evaluation@53:20=>Agent eval]]
The same rule applies to SRE-style agents. Mock logs and metrics in regression
tests before letting the agent touch live systems.

That's why goal-based agent evals should assert the product outcome, not the
exact reasoning path. Regression tests can preserve known successful outcomes
while allowing the agent to choose a different valid sequence of tool calls.
[[cite:building-agentic-ai-engineering-tooling-retrieval-evaluation@56:02=>Building Agentic AI Systems]]

## Production Feedback and Traces

Production behavior keeps offline eval sets fresh through explicit and implicit
feedback. Explicit feedback can be thumbs up or down. Implicit feedback can be a
repeated or reframed query after a bad answer.
[[cite:s23e03-future-of-ai-agents=>The Future of AI Agents]] Those signals
can become [[synthetic-data=>synthetic data]], human labeling work, or new gold
cases. They can also lead to updated prompts, fine-tuning examples, or new
guardrail tests.

In Madhu's team's workflow, when a user reported an incorrect answer, the team
investigated why the judge missed it and added a validation point so the judge
could catch that failure in later queries.[[cite:s26e02-from-ad-hoc-sql-to-ai-agents@35:59=>From Ad-Hoc SQL to AI Agents]]

Production feedback also needs traces. Logs and traces let the team reconstruct
whether the wrong output came from retrieval,
[[context-engineering=>context engineering]], tool use, or generation.
[[cite:practical-llm-engineering-and-rag@27:38=>LLM Logs and Traces]]
For vibe-coded MVPs, the same rule applies earlier. Add logging and trace views
while the prototype is still small. The team can then see prompt inputs,
retrieved context, function calls, and outputs before the workflow grows.

This puts LLM evaluation next to [[Model Monitoring]]
and [[LLM Production Patterns]]
instead of leaving it as an offline score.

## Governance and Guardrails

High-risk LLM workflows need more than accuracy checks. Enterprise agents need
logging and auditability, as well as data lineage and guardrails. Compliance
also matters in sensitive settings such as healthcare and finance.
[[cite:s23e03-future-of-ai-agents=>The Future of AI Agents]] Evaluation in
those settings belongs with
[[Responsible AI and Governance]].

Guardrails can be evaluated like any other product behavior. Unsafe requests
should be refused or routed, and sensitive data shouldn't leak through
retrieved context. Citations should reference allowed sources. Tool calls should
stay inside permission boundaries. Red-team cases then become part of the same
regression suite as ordinary product examples.
