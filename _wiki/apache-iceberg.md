---
layout: wiki
title: "Apache Iceberg"
summary: "Apache Iceberg as an open table format for lake storage, catalogs, governance, interoperability, and lock-in reduction."
related:
  - Data Engineering Platforms
  - Data Lake
  - Delta Lake
  - Delta Lake vs Apache Iceberg
  - Data Warehouse vs Data Lakehouse
  - Modern Data Stack
  - DataOps
  - DuckDB
  - Data Governance
---

Apache Iceberg is an open table format for lakehouse-style storage. Use this
page for Iceberg's metadata, catalog, governance, and multi-engine operating
model. Use [[Delta Lake vs Apache Iceberg]] when the live decision is whether
Iceberg or [[Delta Lake]] fits the team better.

Iceberg sits above Parquet files and below query engines. That separates table
metadata from raw [[data-lake=>data lake]] storage and compute.
[[cite:trends-in-modern-data-engineering@18:17=>Modern Data Engineering Trends]]

[[Data Lake]] covers the storage layer. [[Data Warehouse vs Data Lakehouse]]
covers the warehouse-lakehouse architecture choice. [[Data Engineering Tools]]
covers the wider stack decision across ingestion and transformation. It also
covers orchestration, quality, governance, and activation.

## Table Metadata Over Lake Files

Iceberg gives lake files table behavior by pairing Parquet storage with table
metadata. The table layer can allow updates without rewriting whole files. The
files can stay in open storage while engines use shared metadata to read and
write the data.
[[cite:trends-in-modern-data-engineering@19:11=>Modern Data Engineering Trends]]

Iceberg's metadata is layered. A top-level metadata file points to the current
snapshot. Manifest lists record which files changed and how many rows were
added, and file-level minimum and maximum values let an engine skip files without
listing object storage on every query. [[person:sahilwalia=>Sahil Walia]] ties
this design to Netflix's petabyte-scale tables, where a Hive-style directory
listing made the right files hard to reach.[[cite:s25e05-decoding-open-lakehouse@18:22=>Decoding the Open Lakehouse]][[cite:s25e05-decoding-open-lakehouse@19:11=>Decoding the Open Lakehouse]]

That makes Iceberg a [[data-engineering-platforms=>platform]] topic, not only a
file-format topic. Teams still have to name which engines write tables, which
engines read them, and how jobs create repeatable table changes. If the team is
comparing that multi-engine boundary with Delta Lake's Spark recovery story,
move to [[Delta Lake vs Apache Iceberg]]. The operating work connects Iceberg to
[[DataOps]], [[orchestration]], and
[[Data Quality and Observability]].
[[cite:dataops-principles-and-scalable-data-platforms=>DataOps 101 for Scaling Data Platforms]]

## Catalog Ownership and Lock-In

Catalogs sit next to Iceberg because access, metadata, and lineage live outside
raw storage and compute. A catalog maps data to compute, manages access, and may
also include metadata such as lineage. AWS Glue is one example of this catalog
layer.
[[cite:trends-in-modern-data-engineering@21:27=>Modern Data Engineering Trends]][[cite:trends-in-modern-data-engineering@23:41=>Modern Data Engineering Trends]]

The table format and the catalog are separate choices. Iceberg defines how a
table is laid out and changed. The catalog tracks the latest table state and
controls access, and Glue, Nessie, or an Iceberg REST catalog can fill that
role.[[cite:s25e05-decoding-open-lakehouse@44:00=>Decoding the Open Lakehouse]]

An open table format doesn't remove vendor dependency. Vendors can still capture
value through catalogs, so the dependency boundary moves from files and engines
toward metadata, access, and discovery.
[[cite:trends-in-modern-data-engineering@19:11=>Modern Data Engineering Trends]]
That's the governance question Iceberg doesn't answer.

Catalog ownership should be explicit before Iceberg becomes a lock-in reduction
strategy. Useful catalog entries need technical metadata, lineage, and business
meaning. Enforcement may sit in a catalog interface or in the storage control
plane. That ties Iceberg decisions to [[Data Governance]] as much as to storage.
[[cite:cloud-data-governance@45:04=>Cloud Data Governance]][[cite:cloud-data-governance@54:37=>Cloud Data Governance]]

## Multi-Engine and Headless Pipelines

Iceberg matters when more than one engine needs shared lake tables. The
lakehouse platform separates storage and compute from access, metadata, and
lineage. Iceberg can act as a table-metadata layer between open files and
several compute surfaces.
[[cite:trends-in-modern-data-engineering@18:17=>Modern Data Engineering Trends]]

The same direction appears in smaller cost-aware designs. [[DuckDB]] provides a
local access layer for data pipelines, and headless table formats can pair with
cheap compute such as GitHub Actions. Headless table-format work was already
serving Delta Lake and moving toward similar Iceberg support.
[[cite:trends-in-modern-data-engineering@30:31=>Modern Data Engineering Trends]]
That puts Iceberg inside [[modern-data-engineering-trends=>modern data engineering trends]]
in two settings: governed lakehouses and portable pipelines that still need
open table semantics.

## Deletes, Compaction, and Small Commits

Iceberg handles deletes at the metadata layer first. A delete file marks
specific records as removed, and readers combine it with the data files without
rewriting them. That matters for erasure requests, because the deleted values
still sit in the physical files until a rewrite removes them. Compaction does
that rewrite, and [[person:sahilwalia=>Sahil Walia]] says Iceberg handles it
well.[[cite:s25e05-decoding-open-lakehouse@23:38=>Decoding the Open Lakehouse]][[cite:s25e05-decoding-open-lakehouse@25:00=>Decoding the Open Lakehouse]]

Orphan files and storage growth are routine maintenance that a managed
offering can take over. Walia's comparison is paying someone to mow a lawn you
still own: the data stays yours, and the weekly chore moves
away.[[cite:s25e05-decoding-open-lakehouse@25:39=>Decoding the Open Lakehouse]]

Frequent commits create their own cost. Each streaming commit adds metadata
files, so the metadata can grow faster than the Parquet data. Walia's fix is a
queue such as Kafka with scheduled commits. He advises against Iceberg for small
datasets with high-frequency commits.[[cite:s25e05-decoding-open-lakehouse@38:27=>Decoding the Open Lakehouse]]

## Iceberg Scope

Use Iceberg for table metadata, not for the whole lakehouse decision. A
lakehouse still needs object storage and compute. Teams also need ingress,
egress, self-service SQL, and workflow engines.
[[cite:dataops-principles-and-scalable-data-platforms=>DataOps 101 for Scaling Data Platforms]]
Those platform choices belong in [[Data Warehouse vs Data Lakehouse]] and
[[Data Engineering Platforms]].

Keep Iceberg metadata and catalog details here. Keep interoperability and
lock-in details here too, while Spark-oriented versioning and recovery belong
on [[Delta Lake]]. The direct format decision belongs on
[[Delta Lake vs Apache Iceberg]].
