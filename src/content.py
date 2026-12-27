# Source content for Anil Pantham's portfolio. Employment and achievement figures
# are supplied by the user; articles are educational examples, independent of employer implementations.
NAME = "Anil Pantham"
TITLE = "Senior Data Engineer | Cloud Data Platforms & AI"
EMAIL = "connect@anilpantham.com"
PERSONAL_EMAIL = "anilpanthamk@gmail.com"
PHONE = "(937) 951-8888"
PHONE_HREF = "+19379518888"
LINKEDIN = "https://www.linkedin.com/in/anil-pantham/"
LOCATION = "United States"
ORG = "https://anil-pantham-data-engineering.heroicflour16.chatgpt.site"
JOBS = [
 dict(company="Kroger",role="Senior Data Engineer",location="Cincinnati, OH",dates="Feb 2026 – Present",current=True,desc="Develop and enhance the retail POS lakehouse, including streaming ingestion, nested transaction transformations, batch audit, duplicate detection and reconciliation. Migrated selected Spark workloads from standard Databricks clusters to serverless compute, reducing processing time by 64% and cost per run by 60% for pipelines scheduled every 15 minutes. Support production recovery, monitoring and deployment automation.",tags=["Databricks","Delta Lake","Structured Streaming","Unity Catalog","Azure","Terraform","Dynatrace"]),
 dict(company="Amazon",role="Data Engineer II",location="Dallas, TX",dates="Apr 2025 – Jan 2026",desc="Designed distributed expense-forecasting transformations, automated Airflow orchestration and built reusable PySpark validation and enrichment libraries. Tuned Spark, Athena and Redshift workloads and collaborated with finance teams on curated data delivery. Mentored engineers through code reviews and pair programming.",tags=["Amazon EMR","Apache Spark with Scala","PySpark","Airflow","Redshift","Athena"]),
 dict(company="Kroger",role="Data Engineer",location="Cincinnati, OH",dates="Oct 2024 – Mar 2025",desc="Built Azure-native POS data pipelines, event ingestion, medallion architecture, Delta Lake publishing, Unity Catalog governance, cross-cloud connectivity, and deployment automation.",tags=["Azure Event Hubs","Databricks","Delta Lake","GitHub Actions","Terraform"]),
 dict(company="Vanguard",role="Senior Data Engineer",location="Plano, TX",dates="Feb 2023 – Sep 2024",desc="Refactored Pandas transformations to distributed PySpark, improving processing speed by more than 30%. Automated ETL tasks to reduce manual intervention by 25%, developed CDC workflows and owned schema and metadata for financial data pipelines supporting analytics and ML.",tags=["AWS Glue","Amazon EMR","PySpark","Snowflake","SageMaker","Terraform"]),
 dict(company="Inspire Brands",role="Big Data Engineer",location="Sandy Springs, GA",dates="Feb 2022 – Feb 2023",desc="Built Azure Data Factory workflows and PySpark transformations in Databricks, processed Kafka XML/JSON events, and supported Snowflake and Looker reporting. Configured Azure Monitor alerts and automated deployments through Jenkins and GitHub.",tags=["Azure Data Factory","Databricks","Kafka","Snowflake","Cosmos DB","Looker"]),
 dict(company="Flipkart",role="Data Engineer",location="Bangalore, India",dates="Jan 2021 – Dec 2021",desc="Helped migrate Hadoop and Hive workloads to GCP, designed BigQuery warehouse models and built Dataproc, Dataflow and Pub/Sub pipelines. Automated ingestion and transformations using Cloud Composer and contributed to enterprise architecture roadmaps.",tags=["BigQuery","Dataproc","Dataflow","Pub/Sub","Cloud Composer"]),
 dict(company="Flipkart",role="ETL Developer",location="Bangalore, India",dates="Jan 2020 – Jan 2021",desc="Built Sqoop transfers between Hive and relational databases, implemented Spark Streaming ingestion from Kafka into HDFS, and tuned Hive partitioning and bucketing. Configured secure Hadoop clusters and supported Tableau reporting.",tags=["Hadoop","Hive","Sqoop","Spark Streaming","Kafka","Tableau"]),
]
SPECIALTIES = [
 ("Platform architecture","Medallion, lakehouse, data mesh, warehouse modeling, distributed systems."),
 ("Streaming & batch","Structured Streaming, Kafka, Event Hubs, incremental ingestion, CDC."),
 ("Cloud modernization","AWS, Azure, GCP, migration strategy, serverless and cost-effective compute."),
 ("Reliability & governance","Data quality, reconciliation, observability, disaster recovery, Unity Catalog."),
 ("AI-ready data","Feature engineering, ML pipelines, curated and governed datasets for AI workloads."),
 ("Infrastructure & DevOps","Terraform, CI/CD, Databricks Asset Bundles, secure deployments."),
]
SKILLS = [
 ("Cloud & platform",["Azure","AWS","GCP","Databricks","Delta Lake","Unity Catalog","Snowflake","BigQuery","Redshift"]),
 ("Languages & compute",["Python","PySpark","SQL","Scala","Apache Spark","Spark SQL","Structured Streaming"]),
 ("Streaming & workflows",["Kafka","Azure Event Hubs","AWS Glue","Airflow","ADF","Cloud Composer","Step Functions"]),
 ("Data & AI",["Data modeling","CDC","dbt","ML pipelines","SageMaker","Feature engineering"]),
 ("Infrastructure & operations",["Terraform","CloudFormation","GitHub Actions","Jenkins","Databricks Asset Bundles","Docker","Kubernetes","Dynatrace","Datadog"]),
]
MICROSOFT_TRANSCRIPT = "https://learn.microsoft.com/en-us/users/anilpantham-9852/transcript/d848qay550qzwxo?tab=credentials-tab"
CERTS = [
 dict(mark="MS",issuer="Microsoft",title="Microsoft Certified: DevOps Engineer Expert",status="Active",detail="Issued Sep 2025 · Expires Sep 2027",link=MICROSOFT_TRANSCRIPT),
 dict(mark="MS",issuer="Microsoft",title="Designing Microsoft Azure Infrastructure Solutions (AZ-305)",status="Exam passed",detail="Passed Apr 7, 2025 · Credential listing expires Apr 2027",link=MICROSOFT_TRANSCRIPT),
 dict(mark="AWS",issuer="Amazon Web Services",title="AWS Certified Solutions Architect – Associate",status="Expired",detail="Issued Sep 2022 · Expired Sep 2025",link=None),
]
PROJECTS = [
 dict(slug="retail-sales-platform",company="Kroger",category="Retail • Data platform",title="Enterprise retail sales lakehouse",summary="I build pipelines that turn incoming point-of-sale events into validated sales, payment, tax and discount data. I also work on duplicate detection, late transactions and recovery.",tags=["Azure","Databricks","Delta Lake","Unity Catalog"],diagram=[("Event ingestion","POS / Event Hubs"),("Raw layer","Bronze Delta"),("Validation","Silver Delta"),("Consumption","Gold aggregates")],impact="~4M records/hour",impact_label="Retail processing scale",sections=[
 ('Business problem','Retail analytics depends on a consistent view of sales, returns, discounts, payments and taxes. Duplicate events, late transactions and failed batches can turn apparently successful jobs into incorrect business reporting.'),
 ('My responsibilities','I developed and enhanced batch and near-real-time POS pipelines in Azure Databricks, built Structured Streaming ingestion and transformed nested transaction payloads into curated Delta Lake tables. I implemented batch tracking, audit logging, validation and reconciliation, and supported production incidents through root-cause analysis.'),
 ('Architecture and implementation','Event ingestion feeds a raw bronze layer with source payloads and metadata. Silver transformations validate, deduplicate, enrich and flatten transaction entities, items, taxes, discounts and payments. Gold datasets provide business-oriented aggregates. Unity Catalog controls access and metadata; deployment automation uses Terraform, GitHub Actions and Databricks Asset Bundles.'),
 ('Technical challenge: duplicates and late transactions','I worked on validation and reconciliation to identify missing or duplicate transactions, including discrepancies between raw and curated layers. Stable transaction identity, batch metadata and source-to-target comparisons help distinguish a duplicate business event from a legitimately corrected transaction. Late-arriving records are handled through a targeted repair and reconciliation path, with the affected business scope identified before downstream aggregates are restated.'),
 ('Engineering decisions and trade-offs','Preserving raw events makes investigation and replay possible; curated layers isolate business rules and consumer contracts. Streaming provides timely data, while targeted reprocessing handles corrections that arrive outside the normal processing window. A recovery design must balance replay scope, downstream consistency and the risk of double counting.'),
 ('Production reliability','I configured monitoring and alerts using Datadog and Dynatrace, supported runtime upgrades and provided L2/L3 troubleshooting. Recovery requires a clear distinction between processing progress, successful publication and audit status. A failed batch can partially write outputs; recovery must reconcile the actually committed rows, avoid double counting rolled-back data and verify counts and business totals after the rerun. I worked on batch tracking, reconciliation and operational fixes supporting that recovery process.'),
 ('Outcome and lessons learned','The retail platform handles approximately four million records per hour. Working at this scale reinforced an important lesson: a successful job matters only when its published data is complete, accurate and recoverable.'),
]),
 dict(slug="serverless-modernization",company="Kroger",category="Platform modernization",title="Serverless data processing migration",summary="Migrated selected Spark workloads from standard Databricks clusters to serverless compute, adapting streaming code and monitoring while preserving data quality and recovery behavior.",tags=["Databricks Serverless","Spark","Observability","CI/CD"],diagram=[("Baseline","Runtime & cost"),("Adapt","Compatibility"),("Validate","Data + behavior"),("Roll out","Monitor & tune")],impact="64% shorter processing time",impact_label="Standard clusters vs. serverless",sections=[
 ('Business problem','Improve processing time and operating cost for eligible retail data workloads without changing their business outputs or weakening production reliability.'),
 ('My responsibilities','I worked on the transition from standard Databricks clusters to serverless compute. My work included adapting runtime execution patterns, reviewing dependency and monitoring compatibility, comparing workload behavior, and validating output and recovery behavior before deployment.'),
 ('Technical challenge: runtime compatibility','Serverless changes infrastructure ownership and exposes execution assumptions that are easy to miss in Spark code written for standard clusters. My migration work involved reviewing Spark Connect serialization behavior and session handling in streaming batch callbacks, adapting progress-based metrics and checking that audit and recovery logic still behaved correctly. I treated runtime compatibility separately from optimization: preserve the transformation contract first, then compare performance and cost.'),
 ('Engineering decisions and rollout','I evaluated migration candidates against dependencies, data access, execution patterns and delivery requirements. Regression validation is especially important for stateful streaming and scheduled processing: confirm output parity, batch audit behavior, checkpoint/restart compatibility and the treatment of late or duplicate data. A staged rollout lets QA and engineering compare behavior before broader promotion; monitoring of latency, no-data conditions and failed runs establishes whether the migrated workload is ready for production support.'),
 ('Performance comparison','For selected Spark workloads scheduled every 15 minutes (four runs per hour), moving from standard Databricks clusters to serverless reduced processing time by 64% and cost per run by 60%. Results varied across workloads, so the chart focuses on the selected pipelines that achieved these improvements.'),
 ('Cost measurement and validation','I compared the per-run cost of standard Databricks clusters with serverless compute, using cost per run as the unit of comparison. At four scheduled runs per hour, run-level savings are useful for evaluating a frequently repeated workload. My benchmarking approach also considers input volume, output reconciliation, end-to-end runtime, and startup or retry overhead so performance improvements do not come at the expense of data reliability.'),
 ('Lessons learned','The goal is lower cost and runtime while preserving correct outputs and predictable recovery. Serverless should be evaluated workload by workload; a fast isolated run is not enough to establish a reliable production migration.'),
]),
 dict(slug="financial-forecasting",company="Amazon",category="Financial analytics",title="Financial forecasting data platform",summary="For finance teams at Amazon, I built and tuned Spark pipelines on Amazon EMR to prepare expense data, using Airflow scheduling, shared data checks and analytical queries in Athena and Redshift.",tags=["Amazon EMR","Apache Spark with Scala","Airflow","Redshift"],diagram=[("Ingest","Source datasets"),("Transform","Spark on EMR"),("Orchestrate","Airflow"),("Serve","Athena / Redshift")],impact="Reliable forecasting",impact_label="Business outcome",sections=[
 ('Business problem','Finance and analytics teams need dependable, curated expense data to support forecasting. Large datasets, inconsistent inputs and failures in scheduled transformations can disrupt forecast preparation and reporting.'),
 ('My responsibilities','I designed and optimized financial forecasting pipelines on Amazon EMR using Apache Spark with Scala, PySpark and SQL, automated Airflow DAGs, built reusable validation and exception-handling libraries, and partnered with finance and analytics teams to deliver curated data.'),
 ('Architecture and implementation','AWS Glue ingestion and catalog metadata support source discovery and transformation. Distributed Spark processing shapes financial datasets for consumption through Athena and Redshift. Airflow manages execution dependencies, scheduling and recovery. Shared validation and enrichment components keep repeated pipeline logic consistent.'),
 ('Technical challenge and decisions','At large scale, expensive exchanges, uneven partitions and repeated scans can dominate Spark execution. I performed Spark, Athena and Redshift query tuning. Practical investigations start with the physical plan, stage durations, shuffle and spill, then examine join strategy and data access. For financial forecasting, validation should cover reporting-period keys, source coverage, numerical consistency and expected aggregation grain before a dataset is published.'),
 ('Reliability and delivery','I supported production debugging and coordinated fixes across upstream and downstream teams. Reusable validation and exception handling helped make data issues easier to isolate; code reviews, pair programming and mentoring helped maintain consistent engineering practices.'),
 ('Outcome and lessons learned','Finance teams received curated expense data through repeatable pipelines. The shared validation libraries made common checks easier to maintain and reuse across workflows.'),
]),
 dict(slug="financial-feature-engineering",company="Vanguard",category="Financial data & ML",title="Financial data and ML feature engineering",summary="At Vanguard, I replaced memory-intensive Pandas transformations with distributed PySpark and built incremental pipelines to keep financial datasets in sync for analytics and machine learning.",tags=["PySpark","AWS Glue","Amazon EMR","SageMaker","Snowflake"],diagram=[("Source","Financial data"),("Process","Glue / EMR"),("Curate","Validated features"),("Consume","Analytics / ML")],impact="30%+ faster",impact_label="PySpark refactoring improvement",sections=[
 ('Business problem','Prepare financial data at scale for analytics and ML feature workflows, while making transformations more memory-efficient and reducing repeated manual ETL work.'),
 ('My responsibilities','I owned schema design, metadata and ingestion logic for financial tables, refactored Pandas transformations into distributed PySpark, built CDC pipelines for inserts, updates and deletes, and supported feature engineering with SageMaker and Data Wrangler.'),
 ('Technical challenge: single-node bottlenecks','Pandas operations run primarily in one process and can become constrained by local memory and CPU as data grows. Distributed PySpark spreads processing across partitions, but it brings network shuffle and scheduling overhead. The right choice depends on dataset size, operations and memory needs.'),
 ('Engineering decisions and implementation','I selected suitable compute engines across Amazon EMR, AWS Glue and SageMaker by workload characteristics. I developed ETL workflows using Glue, PostgreSQL and Snowflake, optimized analytical SQL and Hive storage layouts, and automated cloud infrastructure with Terraform and CloudFormation.'),
 ('Data integrity and ML readiness','CDC supports incremental synchronization of inserts, updates and deletes, while explicit schema and metadata ownership improves consistency across environments. A robust design uses a reliable source ordering contract, stable entity keys and replay-safe target writes rather than processing timestamps as the source of truth. For ML features, preserving information availability at prediction time prevents historical training from incorporating late-arriving knowledge; my AI-ready data article demonstrates this pattern with sample SQL.'),
 ('Outcome and lessons learned','Refactoring Pandas logic into PySpark improved processing speed by more than 30%; Python and Bash automation reduced manual ETL intervention by 25%. Distributed processing is most useful where data and compute justify its overhead; smaller workloads can remain on simpler engines.'),
]),
 dict(slug="enterprise-data-integration",company="Inspire Brands",category="Enterprise analytics",title="Cloud-native enterprise data integration",summary="Using Azure Data Factory and Databricks, I processed enterprise data, integrated XML and JSON events through Kafka, and delivered datasets for Snowflake and Looker reporting.",tags=["ADF","Databricks","Kafka","Snowflake","Looker"],diagram=[("Ingest","ADF / Kafka"),("Process","Databricks"),("Store","Cloud lake / DWH"),("Analyze","Looker")],impact="Unified analytics",impact_label="Business outcome",sections=[
 ('Business problem','Enterprise analytics teams needed consistent access to diverse structured and unstructured sources. Fragmented ingestion and inconsistent data preparation made cross-functional reporting difficult and created operational monitoring gaps.'),
 ('My responsibilities','I designed and orchestrated Azure batch and streaming pipelines, developed transformations with Python, PySpark and SQL, automated processing jobs, and built data integration and monitoring solutions supporting enterprise analytics.'),
 ('Architecture and implementation','Azure Data Factory orchestrates ingestion and Databricks transformations. Kafka enables streaming integration for XML and JSON sources; cloud storage and distributed processing support scalable staging. Snowflake and PostgreSQL support analytical storage, Cosmos DB supports NoSQL access, and Looker provides reporting.'),
 ('Engineering decisions and trade-offs','Batch and streaming impose different latency and operating requirements. For scheduled reporting, controlled orchestration and reusable source transformations make delivery predictable; for event-driven XML/JSON ingestion, parsing, malformed-record handling and schema consistency matter. Separate source-specific staging from consumer-facing models to prevent one source format change from becoming a downstream reporting failure. The data warehouse and NoSQL layers serve different query and access needs rather than duplicating every dataset indiscriminately.'),
 ('Operational improvements','I configured Azure Monitor alerts, optimized compute and NoSQL throughput, automated deployments via Jenkins and GitHub, and developed reusable integration workflows. The practical objective was to make issues detectable and reduce repeated operational effort.'),
 ('Outcome and lessons learned','The integration pipelines gave reporting teams a consistent way to consume data from different enterprise sources. Reusable workflows and alerts made it easier to troubleshoot ingestion or processing issues without rebuilding pipelines.'),
]),
 dict(slug="hadoop-to-gcp",company="Flipkart",category="Cloud migration",title="Hadoop to GCP data modernization",summary="My work at Flipkart included moving Hadoop and Hive workloads to GCP, building Spark and streaming pipelines, and automating data movement into BigQuery with Cloud Composer and validation checks.",tags=["BigQuery","Dataproc","Dataflow","Pub/Sub"],diagram=[("Legacy","Hadoop / Hive"),("Cloud processing","Dataproc / Dataflow"),("Warehouse","BigQuery"),("Analytics","Reporting")],impact="Cloud modernization",impact_label="Architecture outcome",sections=[
 ('Business problem','Modernize legacy Hadoop and Hive processing while preserving enterprise analytics access to data sourced from applications and databases.'),
 ('My responsibilities','I helped architect the move from Hadoop to GCP, developed batch and real-time pipelines, modeled a data warehouse migrated to BigQuery, automated Cloud Composer workflows and built data quality checks and monitoring. Earlier, I developed and optimized Hadoop, Hive, Sqoop and Spark-based ETL systems.'),
 ('Architecture and implementation','The cloud design uses Cloud Storage for staging, Dataproc and Dataflow for distributed processing, Pub/Sub for event-driven ingestion, and BigQuery for analytical data. Cloud Composer coordinates movement from storage through transformation into the warehouse. IAM and secure deployment workflows support controlled delivery.'),
 ('Migration strategy and trade-offs','Moving workloads is not the same as reproducing a legacy cluster in the cloud. My earlier Hadoop work included Hive partitioning, bucketing, Sqoop transfer jobs and Spark/Kafka ingestion; that experience informed the migration toward managed GCP services. Inventory Hive transformations and storage formats, distinguish Spark jobs suited to Dataproc from streaming integration and warehouse-native SQL, and validate business grain rather than copying the legacy job graph verbatim.'),
 ('Validation and cutover principles','I implemented data quality checks and warehouse models. A safe cutover should compare equivalent source and target partitions, distinct keys and relevant business totals; investigate discrepancies, confirm consumer readiness and retain a rollback path.'),
 ('Outcome and lessons learned','The move to managed GCP services simplified the Hadoop-based processing architecture and opened a path to warehouse-native analytics. My main takeaway was to preserve the shape and meaning of the data, not simply translate legacy processing jobs.'),
]),
]
# Each tutorial is deliberately framed as a general engineering pattern, not
# employer-specific code or a claim about a confidential production system.
ARTICLES = [
 dict(slug="serverless-migration",category="Platform architecture",title="Migrating Spark workloads to serverless: an engineering playbook",dek="Start with workload evidence, preserve correctness, and compare the full operational cost before scaling the rollout.",read=4,diagram=[("Measure","Baseline"),("Classify","Workload fit"),("Validate","Same data + outputs"),("Promote","Observe & rollback")],sections=[
 ("The objective is outcomes, not compute labels","Serverless can reduce infrastructure management and startup overhead, but the right choice depends on the workload. A compute migration should have a defined baseline: input volume, runtime, resource consumption, failure rate, cost, and output quality. Compare representative runs with the same data scope and business logic."),
 ("Prove compatibility before migration","Audit runtime dependencies, libraries, networking, secrets, data access, and orchestration assumptions. Separate code changes required for runtime compatibility from performance tuning. A migration is easier to troubleshoot when the functional contract does not change."),
 ("Build a benchmark that captures the whole workload","Measure both execution and end-to-end completion time, including startup, retries, waiting and downstream dependencies. Normalize cost by successful processed volume. Retain input size and result counts with every measurement to avoid comparing unrelated workload conditions."),
 ("Example: capture comparable run metrics","Record total cost, input and output counts, end-to-end duration and validation status. The normalized metric is undefined for zero input or invalid output; retain the raw spend for those runs instead of using a fake denominator."),
 ("Release with evidence","Begin with a controlled test scope and verify output reconciliation, duplicate detection and error recovery. Define a rollback path, support runbook and alert thresholds before promoting. Detect workload-specific regressions instead of assuming all workloads benefit equally."),
 ("Trade-off","Serverless shifts infrastructure management toward the platform but can also expose restrictions around dependencies, networking and execution APIs. Measure real performance and total cost rather than relying on expectations."),
 ('Practical scenario: test the baseline','Suppose a validated run processes 2 million records and costs $8: its normalized cost is $4 per million. A run with zero input and $0.20 compute spend has no meaningful cost per million, but the $0.20 must still appear in total operating cost. Compare several equivalent runs, including retries and no-data runs, instead of extrapolating a single fast result.')],code=("python",'''from dataclasses import dataclass
from typing import Optional

@dataclass
class RunMetrics:
    input_rows: int
    output_rows: int
    duration_seconds: float
    cost_usd: float
    validated: bool

    @property
    def cost_per_million(self) -> Optional[float]:
        if not self.validated or self.input_rows <= 0:
            return None
        return self.cost_usd * 1_000_000 / self.input_rows

# Include total cost and runtime even for failed or empty runs.
# Compare equivalent inputs and validated outputs across compute modes.
'''),takeaway="Optimize for validated delivery, recovery, and cost per successful workload — not just runtime."),
 dict(slug="medallion-architecture",category="Platform architecture",title="Designing a reliable medallion architecture",dek="Make the contract between bronze, silver, and gold layers explicit, recoverable, and measurable.",read=4,diagram=[("Bronze","Raw + metadata"),("Silver","Validated records"),("Gold","Business measures")],sections=[
 ("Treat layers as contracts","A medallion architecture works best when each layer has a clear responsibility. Bronze retains source events and ingestion metadata; silver resolves validation, deduplication, and normalization; gold produces business-defined measures. Independent responsibilities enable targeted recovery and a clearer ownership model."),
 ("Define the grain and keys","Before writing a transformation, document what one row represents and which keys identify it. At every layer, specify how updates, deletes and duplicates are handled. Distinguish record identity from processing batch identity."),
 ("Build for correction and replay","Capture deterministic inputs alongside processing metadata. If validated records change, identify affected gold buckets and rebuild or merge them from the authoritative silver dataset. Do not rely on a timestamp alone to decide whether a business event is new."),
 ("Example: normalize and select a deterministic latest record","Window functions can establish an explicit winner for each business key. For equal versions, use a deterministic tie-breaker supplied by the source contract."),
 ("Observe business-level quality","Track counts at each boundary, but also reconcile relevant business measures such as monetary totals, item quantities and exception counts. A successful batch is not the same as a correct batch."),
 ("Trade-off","Extra layers improve observability and recoverability but add compute, latency, storage and operational boundaries. Use the simplest layer structure that satisfies the actual business and recovery requirements."),
 ('Practical scenario: a corrected retail transaction','An event arrives with amount 25 and source version 1, then a corrected amount 20 with version 2. Silver should retain the version-2 value; gold must adjust the affected business bucket by 5 rather than add 20 as a new sale. Validate that replaying either event leaves the same final result. If the source cannot provide reliable version ordering, resolve ambiguity before publishing.')],code=("python",'''from pyspark.sql import Window, functions as F

w = Window.partitionBy("event_id").orderBy(
    F.col("source_version").desc(),
    F.col("source_sequence").desc()
)
latest = (bronze.withColumn("_rank", F.row_number().over(w))
         .filter(F.col("_rank") == 1)
         .drop("_rank"))
'''),takeaway="A dependable lakehouse is defined by its data contracts and recovery model, not simply its layer names."),
 dict(slug="idempotent-pipelines",category="Reliability",title="Building data pipelines that can safely run twice",dek="Deterministic identities, idempotent writes and explicit publication boundaries prevent retries from corrupting data.",read=4,diagram=[("Input","Stable identity"),("Transform","Deterministic"),("Write","Scoped merge"),("Check","Reconcile")],sections=[
 ("Why retry safety matters","Distributed data workflows fail for ordinary reasons: transient service failures, exhausted resources, schema changes and partial writes. A successful retry should deliver the intended final state without silently duplicating records."),
 ("Establish repeatable record identity","Use source event IDs or stable business keys plus source ordering metadata. Avoid randomly generated identifiers that change on replay. Specify whether the target represents immutable events, current state, or history."),
 ("Choose an idempotent target strategy","Append-only datasets need duplicate detection or event identity enforcement. Current-state tables need conditional upserts that reject stale updates. Aggregated outputs may be rebuilt for affected partitions using atomic replacement where supported."),
 ("Example: conditional upsert","The following teaching example assumes that incoming changes contain at most one latest row per ID and that the target supports the shown merge syntax."),
 ("Design for partial failures","A checkpoint cannot make writes to multiple independent sinks atomic. Store clear publication state, identify incomplete outputs, and decide how each sink should be reconciled or rebuilt before the next retry."),
 ("Test the unhappy paths","Run the same batch twice, stop after a partial write, replay an older version after newer data, and validate downstream measures after changes. A recovery test belongs in the data contract."),
 ('Practical scenario: recover from partial completion','A batch merges customer state successfully but fails before publishing its audit record. Restart with the same input keys and versions; the merge must not overwrite newer versions or insert duplicates. Confirm both target state and audit/publication state after retry. In a multi-sink workflow, an explicit per-sink completion record and reconciliation are preferable to assuming checkpoints make the sinks atomic.')],code=("sql",'''MERGE INTO customer_state AS t
USING latest_incoming AS s
ON t.customer_id = s.customer_id
WHEN MATCHED AND s.source_version > t.source_version
  THEN UPDATE SET *
WHEN NOT MATCHED THEN INSERT *;
'''),takeaway="Every data pipeline needs a failure contract, not only a success contract."),
 dict(slug="late-arriving-events",category="Streaming & batch",title="Late-arriving events, replay, and reconciliation",dek="Design event-time and business-date pipelines so delayed data can be incorporated without silently changing unrelated results.",read=4,diagram=[("Arrive","Event + ingest time"),("Detect","Lateness / gaps"),("Reprocess","Affected scope"),("Publish","Reconcile")],sections=[
 ("Keep event time separate from arrival time","A real business event may occur before ingestion, or be corrected after initial delivery. Store both event-time and ingestion-time fields. Downstream grain should follow the business definition, not simply the date on which a job happened to run."),
 ("Specify lateness semantics","Watermarking limits state in streaming aggregations; it is not a guarantee that all late business events are accepted. Decide what happens beyond the allowed lateness, including quarantine, scheduled reconciliation or explicit restatement."),
 ("Scope repair correctly","Determine the exact affected date, key or partition from late arrivals. Rebuild only that scope from the validated source of truth. Retain the linkage to an originating event or change version so that future replay remains traceable."),
 ("Example: classify delayed data","This simple SQL illustration uses event and arrival timestamps to surface delayed records. The threshold is illustrative and should match the source contract."),
 ("Reconcile, then publish","Compare record counts and relevant business measures before and after repair. Downstream publication should make the corrected scope visible consistently and preserve an auditable trail."),
 ("Trade-off","Wider lateness windows improve completeness but may increase streaming state size, compute and delay. A separate repair path can reduce streaming-state pressure while preserving historical accuracy."),
 ('Practical scenario: repair a closed day','A Monday sale arrives Wednesday. Preserve Monday as its business date; classify the arrival using ingestion time. Identify the impacted store/day scope, recompute the relevant aggregate from the validated source, and verify amounts and distinct transaction counts before releasing the correction. A safe repair leaves unrelated partitions unchanged.')],code=("sql",'''SELECT
  event_id,
  CAST(event_time AS DATE) AS business_date,
  event_time,
  ingestion_time
FROM incoming_events
WHERE ingestion_time >= event_time + INTERVAL 1 DAY;
'''),takeaway="Late data is a normal data lifecycle event; recovery and restatement should be intentional design choices."),
 dict(slug="spark-performance",category="Performance",title="Spark performance tuning: start with the query plan",dek="Find expensive shuffles, inefficient scans and skew before increasing compute.",read=4,diagram=[("Inspect","Physical plan"),("Diagnose","Tasks / stages"),("Optimize","Data movement"),("Measure","Runtime + quality")],sections=[
 ("Find out where the time goes","Review the physical plan and execution metrics. Look for exchange operators, sorts, inefficient joins, repeated scans, spills and skewed tasks. Compute scaling can mask inefficient work, but it rarely removes the cause."),
 ("Push down and prune where possible","Filter early when predicates can be pushed to the source and select only necessary columns. Choose a layout aligned with common reads. Avoid overpartitioning small datasets or leaving very large partitions that create stragglers."),
 ("Choose joins using evidence","A broadcast join can remove a shuffle when one side is small enough, but broadcasting a large table can exhaust executor memory. Inspect actual size and skew before adding hints. Favor built-in expressions where possible instead of row-wise Python UDFs."),
 ("Example: inspect a realistic transformation","A readable transformation makes both optimization and review easier. The formatted explain plan exposes the selected physical strategy; validate observations with task metrics."),
 ("Benchmark the result","Compare representative runtime, shuffle volume, spill, compute consumption and validated output counts. Change one primary variable at a time so performance improvements can be understood and reproduced."),
 ("Trade-off","More partitions can improve parallelism while increasing task scheduling and small-file overhead. Compression, partition design and compute sizing depend on the workload rather than a universal setting."),
 ('Practical scenario: investigate a slow join','One Spark stage has a few tasks that take many times longer than the median. Inspect partition sizes and key distribution before raising executor resources. Compare shuffle read, spill, task-duration distribution and output equality after choosing a new join strategy. A small lookup table may suit broadcasting; a large, skewed table may need different partitioning or skew handling.')],code=("python",'''from pyspark.sql import functions as F

sales = transactions.filter(F.col("business_date") == run_date)
result = (sales.select("store_id", "amount")
          .groupBy("store_id")
          .agg(F.sum("amount").alias("total_sales")))

result.explain("formatted")
'''),takeaway="Optimize the work Spark performs first; tune the compute resources afterward."),
 dict(slug="cdc-state-sync",category="Streaming & batch",title="Change data capture: more than an incremental load",dek="Design a reliable change contract for inserts, updates, deletes, sequence ordering, and replay.",read=4,diagram=[("Snapshot","Known position"),("Change log","Ordered changes"),("Apply","Latest state"),("Verify","Reconcile")],sections=[
 ("Start with a change contract","Each event needs a source key, operation type, and reliable ordering metadata. Understand whether the source provides before/after values, tombstones, full snapshots or only partial changes."),
 ("Coordinate initial load with change capture","An initial snapshot must align with a known source position. A gap or inconsistent boundary can miss changes or apply duplicates. Document how the producer and consumer establish the position and how replay is handled."),
 ("Preserve ordering and deletion semantics","Updates can arrive late or in a different order than processing. Use the source's version or sequence contract rather than ingestion time. Decide whether deletes remove rows, set a tombstone, or retain a historical version."),
 ("Example: retain the last ordered change","This teaching query selects the latest source sequence per key before a merge. For a production system, tie-breaker uniqueness and delete handling must be explicit."),
 ("Validate downstream state","Track lag, change counts, duplicate keys and unexpected operation types. Periodically compare target state with an authoritative source and validate schema evolution before applying affected records."),
 ("Trade-off","CDC may reduce scanning, but source logs, retention, ordering, replays and schema compatibility become important operating responsibilities."),
 ('Practical scenario: updates arrive out of order','For a single entity, source sequence 13 arrives before sequence 12. Retain the sequence-13 state, reject stale mutations, and preserve delete/tombstone semantics if sequence 13 is a delete. Test initial snapshot boundaries, gaps in source retention and replay of an already applied change. The query requires an unambiguous order per entity.')],code=("sql",'''WITH ranked AS (
  SELECT *,
    ROW_NUMBER() OVER (
      PARTITION BY entity_id ORDER BY source_sequence DESC
    ) AS rn
  FROM change_events
)
SELECT * FROM ranked WHERE rn = 1;
'''),takeaway="The real success criterion of CDC is correct state synchronization."),
 dict(slug="data-observability",category="Reliability",title="Data observability that catches business failures",dek="Connect operational health and data-quality signals so the platform detects incorrect data, not merely failed jobs.",read=4,diagram=[("Collect","Run metadata"),("Check","Data contracts"),("Alert","Actionable signals"),("Recover","Runbook")],sections=[
 ("Monitor outputs, not only compute","A green job dashboard says code ran, not that its outputs are complete or correct. Distinguish infrastructure health, workflow health, freshness, volume, shape and business-level correctness."),
 ("Define meaningful baselines","Expected record counts vary by day, business activity and source. Decide which rules are hard contracts and which are anomaly signals. Monitor success-to-failure transitions, no-data conditions and delayed publication against clear service expectations."),
 ("Include reconciliation measures","Compare input and output counts where transformations preserve grain. When grain changes, compare relevant measures instead: quantities, totals, distinct keys or rejected records. Store batch-level audit metadata for investigation."),
 ("Example: audit an expected publication window","Join an independent registry of enabled pipelines that are already due to a history of successful publications. Starting from the registry ensures pipelines that have never succeeded are included. This example assumes hourly freshness and that first_expected_at is the first publication deadline; use a per-pipeline threshold for mixed schedules."),
 ("Route alerts to action","Provide an owner, affected scope, run ID, evidence and a recovery runbook. Avoid repeating the same incident as unrelated low-value messages. Separate urgent alerts from diagnostic metrics."),
 ("Trade-off","More signals are not automatically better. A small set of actionable, well-understood indicators can outperform an elaborate dashboard without ownership or thresholds."),
 ('Practical scenario: failed first run','Consider three due pipelines: one last succeeded ten minutes ago, one last succeeded ninety minutes ago, and one has only failed runs. For an hourly threshold, the latter two should alert. A pipeline not yet due should not alert. Test no audit history, first-run failures, stale success and disabled pipelines against the registry.')],code=("sql",'''WITH success AS (
  SELECT pipeline_name, MAX(completed_at) AS last_success
  FROM pipeline_audit
  WHERE status = 'SUCCESS'
  GROUP BY pipeline_name
)
SELECT p.pipeline_name, s.last_success
FROM expected_pipelines p
LEFT JOIN success s ON p.pipeline_name = s.pipeline_name
WHERE p.enabled = TRUE
  AND p.first_expected_at <= CURRENT_TIMESTAMP
  AND (
    s.last_success IS NULL
    OR s.last_success < CURRENT_TIMESTAMP - INTERVAL 1 HOUR
  );
'''),takeaway="Good data observability measures whether the business can safely consume the data."),
 dict(slug="disaster-recovery",category="Reliability",title="Disaster recovery for stateful data processing",dek="Design recovery around durable inputs, consistent state, explicit publication points and tested failover procedures.",read=5,diagram=[("Preserve","Source + checkpoints"),("Recover","Consistent boundary"),("Replay","Affected workload"),("Validate","Reconciled output")],sections=[
 ("Start with recovery objectives","Define what data loss is acceptable and how quickly service must resume. Translate these objectives into durable storage, checkpoint retention, replication, metadata availability and an operational runbook."),
 ("Treat state as part of the system","A streaming checkpoint contains progress and possibly state needed to resume correctly. Its compatibility depends on the processing contract and runtime. Do not delete or move state without a recovery plan and an understanding of the target sink."),
 ("Identify a consistent boundary","Record the last known successful business publication boundary. Reconstruct inputs or valid state as of that boundary, then resume replay with deterministic output behavior. If a checkpoint or intermediate dataset is missing, rebuild from authoritative inputs where feasible."),
 ("Example: capture a recovery publication point","The runbook can use audit metadata to identify the last validated publish. A checkpoint and downstream output may have different failure boundaries, so both must be verified."),
 ("Test recovery before the incident","Run failover drills with incomplete writes, late records, unavailable state, and replay from older boundaries. Verify data-level equivalence and document both automated and manual steps."),
 ("Trade-off","Checkpoint and data retention improve recovery coverage but cost storage; replication can introduce lag and consistency complexities. Align the design with the actual recovery objectives."),
 ('Practical scenario: lost checkpoint','If a streaming checkpoint becomes unavailable, first identify the last validated publication and whether raw inputs are still retained. Rebuild the affected scope from authoritative data when feasible, restore consistent progress, and replay without duplicating existing outputs. Verify business totals before resuming downstream delivery; do not simply create a fresh checkpoint against an already populated sink.')],code=("sql",'''SELECT pipeline_name, MAX(published_at) AS recovery_boundary
FROM publication_log
WHERE validation_status = 'PASSED'
GROUP BY pipeline_name;
'''),takeaway="Reliable recovery starts with a known consistent state and a verified path to replay."),
 dict(slug="data-governance",category="Platform architecture",title="Practical governance for a multi-cloud data platform",dek="Balance discoverability, access control, lineage, and delivery velocity with explicit data ownership.",read=4,diagram=[("Register","Catalog + owner"),("Protect","Access policies"),("Trace","Lineage + quality"),("Serve","Approved consumers")],sections=[
 ("Govern a product, not just a storage location","Reliable governance connects datasets with business meaning, ownership, access requirements, classification and quality expectations. A table path alone does not tell downstream users which dataset is authoritative."),
 ("Separate environments and privileges","Define roles for developers, deployment identities and consumers. Use least-privilege permissions, approved secret-management services, and explicit environment separation. Restrict production access according to organizational requirements."),
 ("Make metadata actionable","Maintain dataset descriptions, keys, grain, freshness expectations and source lineage. Have a process for schema changes and consumer communication. Ensure ownership and incident escalation paths remain discoverable."),
 ("Example: access by role","The following SQL illustrates the concept of granting a consumer role access to a governed dataset or schema. Exact syntax and privileges vary across platforms."),
 ("Validate cross-cloud access","Use controlled network and identity boundaries for cross-cloud resources. Log access and confirm that private data does not unintentionally pass through unauthorized endpoints."),
 ("Trade-off","Governance overhead is justified when it improves trust and accountability. Too much manual approval can slow engineering; automated policy checks and well-defined roles support secure delivery at scale."),
 ('Practical scenario: onboard a reporting consumer','A reporting group requires curated totals but not raw personal identifiers. Grant catalog and schema traversal plus read access to the necessary curated dataset, then verify access as the consumer identity. Test a denied raw-data read, lineage visibility and ownership contacts. Avoid broad workspace-level grants when one dataset is sufficient.')],code=("sql",'''-- Illustrative permission pattern; adapt to your catalog.
GRANT USE CATALOG ON CATALOG analytics TO data_consumers;
GRANT USE SCHEMA ON SCHEMA analytics.curated TO data_consumers;
GRANT SELECT ON TABLE analytics.curated.daily_sales TO data_consumers;
'''),takeaway="A governed platform makes trusted data accessible to the right people with clear accountability."),
 dict(slug="ml-ready-data",category="AI & data engineering",title="Building AI-ready data pipelines before building models",dek="Create reproducible, governed features and training datasets so downstream machine learning and AI workflows remain trustworthy.",read=4,diagram=[("Ingest","Source snapshots"),("Validate","Quality contracts"),("Feature","Time-aware logic"),("Deliver","Training / inference")],sections=[
 ("Data quality is a model quality problem","Model performance depends on the consistency, relevance and representativeness of data. Operational datasets built for reporting are not automatically appropriate training datasets. Document the entity grain, label definition, and feature availability."),
 ("Avoid time leakage","Features must reflect both when the business event occurred and when the data became available to the model. A transaction recorded yesterday but ingested tomorrow was not available for today’s prediction. Preserve event time, availability time and version history to avoid leakage from late data or retroactive corrections."),
 ("Use validated and reusable transformations","Create shared feature transformations with tests, missing-value policies, and schema controls. Where appropriate, reuse the same transformation logic for training and inference, and track the data snapshot used for each run."),
 ("Example: time-aware features","This query counts immutable events in the prior 30 days only if the event was available by the prediction time. Assume example_id and event_id are unique, timestamps share a time basis, and available_at captures actual feature availability rather than source event time. For mutable events, select the appropriate historical version as of that timestamp before aggregating."),
 ("Monitor distribution and freshness","Check null rates, data volume, feature distribution and timeliness after deployment. Track changes in source behavior and evaluate whether models or feature transformations need review."),
 ("Trade-off","Richer feature sets can increase predictive value but also complexity, cost and governance requirements. Prioritize reproducibility and stable contracts over collecting every available data point."),
 ('Practical scenario: a late event would leak information','A prediction runs Tuesday at 09:00. An event occurred Monday but only became available Tuesday at 10:00: it must be excluded even though its event time is earlier. An event available Tuesday at 08:00 may be included if it falls in the window. Test both future event timestamps and late availability, including boundary timestamps and historically available corrections.')],code=("sql",'''SELECT
  p.example_id,
  COUNT(e.event_id) AS prior_event_count
FROM prediction_examples p
LEFT JOIN events e
  ON p.entity_id = e.entity_id
 AND e.event_time < p.prediction_time
 AND e.event_time >= p.prediction_time - INTERVAL 30 DAYS
 AND e.available_at <= p.prediction_time
GROUP BY p.example_id;
'''),takeaway="AI systems become more dependable when data pipelines are designed for reproducibility, evidence and governance."),
]
