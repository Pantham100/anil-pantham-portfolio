from pathlib import Path
import sys
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import LETTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, KeepTogether
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from xml.sax.saxutils import escape
from content import JOBS, NAME, TITLE, EMAIL, PERSONAL_EMAIL, PHONE, LINKEDIN, CERTS, MICROSOFT_TRANSCRIPT
OUT=Path(__file__).resolve().parents[1]/"dist"/"Anil-Pantham-Resume.pdf"
def _font_paths():
    candidates=[
        (Path('/usr/share/fonts/truetype/dejavu')/'DejaVuSans.ttf', Path('/usr/share/fonts/truetype/dejavu')/'DejaVuSans-Bold.ttf'),
        (Path(r'C:\Windows\Fonts\DejaVuSans.ttf'), Path(r'C:\Windows\Fonts\DejaVuSans-Bold.ttf')),
        (Path(r'C:\Windows\Fonts\arial.ttf'), Path(r'C:\Windows\Fonts\arialbd.ttf')),
    ]
    for regular,bold in candidates:
        if regular.exists() and bold.exists():
            return regular,bold
    raise FileNotFoundError('No usable TrueType fonts found for the resume PDF')
regular_font,bold_font=_font_paths()
pdfmetrics.registerFont(TTFont('DVSans',str(regular_font)))
pdfmetrics.registerFont(TTFont('DVSansBold',str(bold_font)))
pdfmetrics.registerFontFamily('DVSans',normal='DVSans',bold='DVSansBold')
NAVY=colors.HexColor('#14243a'); TEAL=colors.HexColor('#096d76'); GREY=colors.HexColor('#43556b'); LINE=colors.HexColor('#d5e1e9')
styles={
 'name':ParagraphStyle('name',fontName='DVSansBold',fontSize=28,leading=31,textColor=NAVY,spaceAfter=4),
 'title':ParagraphStyle('title',fontName='DVSansBold',fontSize=11.5,leading=15,textColor=TEAL,spaceAfter=7),
 'contact':ParagraphStyle('contact',fontName='DVSans',fontSize=9,leading=13,textColor=GREY,spaceAfter=10),
 'section':ParagraphStyle('section',fontName='DVSansBold',fontSize=11,leading=15,textColor=TEAL,spaceBefore=8,spaceAfter=4),
 'body':ParagraphStyle('body',fontName='DVSans',fontSize=9.25,leading=12.2,textColor=NAVY,spaceAfter=4),
 'bullet':ParagraphStyle('bullet',fontName='DVSans',fontSize=9.2,leading=12.3,textColor=NAVY,leftIndent=11,firstLineIndent=-9,spaceAfter=3),
 'job':ParagraphStyle('job',fontName='DVSansBold',fontSize=10.2,leading=14,textColor=NAVY,spaceAfter=2),
 'jobdate':ParagraphStyle('jobdate',fontName='DVSans',fontSize=8.9,leading=12,textColor=GREY,spaceAfter=4),
 'small':ParagraphStyle('small',fontName='DVSans',fontSize=8.7,leading=12,textColor=GREY,spaceAfter=4),
 'metric':ParagraphStyle('metric',fontName='DVSansBold',fontSize=16,leading=20,textColor=TEAL),
 'metricdesc':ParagraphStyle('metricdesc',fontName='DVSans',fontSize=8.3,leading=11.5,textColor=NAVY),
}
def p(t,k='body'):return Paragraph(t,styles[k])
def sec(t):return p(t.upper(),'section')
def bullet(t):return p('• '+escape(t),'bullet')
def job(j,points):
  return [p(escape(f"{j['company']} | {j['role']}"),'job'),p(escape(f"{j['location']}  |  {j['dates'].replace('–','-')}"),'jobdate'),*[bullet(v) for v in points],Spacer(1,5)]
def footer(c,doc):
  w,h=LETTER
  c.setStrokeColor(LINE);c.line(43,39,w-43,39)
  c.setFont('DVSans',8);c.setFillColor(GREY);c.drawString(43,27,'Anil Pantham  |  Senior Data Engineer')
  c.drawRightString(w-43,27,f'Page {doc.page}')
doc=SimpleDocTemplate(str(OUT),pagesize=LETTER,rightMargin=43,leftMargin=43,topMargin=35,bottomMargin=49,title='Anil Pantham - Senior Data Engineer Resume',author=NAME,subject='Professional resume')
story=[p(NAME,'name'),p(TITLE,'title'),p(f'United States  |  <link href="mailto:{EMAIL}" color="#096d76">{EMAIL}</link>  |  <link href="mailto:{PERSONAL_EMAIL}" color="#096d76">{PERSONAL_EMAIL}</link>  |  {PHONE}<br/><link href="{LINKEDIN}" color="#096d76">linkedin.com/in/anil-pantham</link>','contact'),
 sec('Professional summary'),p('Senior Data Engineer with 8+ years of experience building batch and streaming pipelines, cloud-native platforms, distributed processing and AI-ready data solutions across AWS, Azure and GCP. Specializes in lakehouse and warehouse architecture, data quality, reconciliation, infrastructure automation, performance optimization, and production reliability.'),
 sec('Selected engineering impact')]
rows=[[p('64%','metric'),p('60%','metric'),p('~4M','metric')],[p('Processing time reduction on selected workloads','metricdesc'),p('Cost reduction per run on selected workloads','metricdesc'),p('Records processed per hour','metricdesc')]]
t=Table(rows,colWidths=[175,175,176],hAlign='LEFT')
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#eef6f7')),('VALIGN',(0,0),(-1,-1),'TOP'),('BOX',(0,0),(-1,-1),.4,LINE),('INNERGRID',(0,0),(-1,-1),.3,LINE),('LEFTPADDING',(0,0),(-1,-1),10),('RIGHTPADDING',(0,0),(-1,-1),10),('TOPPADDING',(0,0),(-1,0),8),('BOTTOMPADDING',(0,-1),(-1,-1),9)]))
story+=[t,Spacer(1,4),sec('Technical expertise'),
 p('<b>Cloud &amp; platforms:</b> AWS, Azure, GCP, Databricks, Delta Lake, Unity Catalog, Snowflake, BigQuery, Redshift, Azure Synapse.'),
 p('<b>Languages &amp; processing:</b> Python, PySpark, SQL, Scala, Apache Spark, Spark SQL, Structured Streaming, Kafka, Azure Event Hubs, Hadoop.'),
 p('<b>Orchestration &amp; operations:</b> Airflow, AWS Glue, ADF, Cloud Composer, Step Functions, Terraform, CloudFormation, GitHub Actions, Databricks Asset Bundles, Jenkins, Kubernetes, Dynatrace, Datadog.'),
 p('<b>Data &amp; AI:</b> Data modeling, CDC, governance, data quality, feature engineering, ML pipelines, SageMaker.'),
 sec('Professional experience')]
story+=job(JOBS[0],[
'Design and enhance a scalable retail POS data platform using Azure Databricks, Python, PySpark, Structured Streaming, Spark SQL, Delta Lake, and medallion architecture.',
'Migrated selected Spark workloads from standard Databricks clusters to serverless compute, reducing processing time by 64% and cost per run by 60% for pipelines scheduled every 15 minutes.',
'Support approximately 4 million records per hour; deliver data quality, batch tracking, reconciliation, late-arriving transaction processing, and robust operational recovery.',
'Implement Unity Catalog governance, secure cross-cloud connectivity, Terraform provisioning, CI/CD via GitHub Actions and Databricks Asset Bundles, and Datadog/Dynatrace alerting.'])
story+=job(JOBS[1],[
'Developed distributed financial forecasting transformations on Amazon EMR using Apache Spark with Scala, PySpark and SQL, supporting curated analytical datasets.',
'Automated Airflow DAGs, Glue cataloging and ETL, Athena and Redshift consumption, reusable validation libraries, and Spark performance tuning.',
'Partnered with finance and analytics teams, mentored junior engineers and supported production troubleshooting and recovery.'])
story+=[PageBreak(),sec('Professional experience - continued')]
story+=job(JOBS[2],[
'Built batch and structured streaming POS pipelines with Azure Event Hubs, Databricks and Delta Lake; implemented validation, enrichment, audit logging and governed publication.',
'Provisioned infrastructure using Terraform, delivered secure GCP connectivity and automated deployments with GitHub Actions and Databricks configuration.',
'Configured Datadog and Dynatrace monitoring, managed runtime upgrades and provided L2/L3 production support.'])
story+=job(JOBS[3],[
'Built financial and ML feature-engineering pipelines using Amazon EMR, Glue, PySpark, SQL, Snowflake, SageMaker and CDC synchronization.',
'Refactored Pandas processing into distributed PySpark, improving processing speed by 30%+; reduced manual ETL intervention by 25% with Python and Bash automation.',
'Optimized SQL, Hive storage, compute selection and infrastructure automation using Terraform and CloudFormation.'])
story+=job(JOBS[4],[
'Designed batch and streaming workflows with Azure Data Factory, Databricks, PySpark, Kafka, Azure storage, Snowflake and Cosmos DB.',
'Built reusable data integration, monitoring, automated deployment and analytical reporting workflows for enterprise users.'])
story+=job(JOBS[5],[
'Developed GCP batch and streaming pipelines using BigQuery, Dataproc, Dataflow, Pub/Sub and Cloud Composer; modernized Hadoop workloads and warehouse models.',
'Implemented data quality checks, orchestration, monitoring, APIs, CI/CD and enterprise analytics while contributing to data architecture roadmaps.'])
story+=job(JOBS[6],[
'Developed Hadoop, Hive, Sqoop and Spark pipelines, integrated Kafka streaming, configured secure clusters and optimized ETL workloads for analytics.'])
story += [sec('Education'),p('<b>Master’s in Information Technology</b> | University of the Cumberlands, Kentucky | 2023 | GPA 4.0'),
          sec('Certifications & exams'),
          p('<b>Microsoft Certified: DevOps Engineer Expert</b> | Issued Sep 2025; expires Sep 2027'),
          p('<b>Designing Microsoft Azure Infrastructure Solutions (AZ-305)</b> | Exam passed Apr 7, 2025'),
          p('<b>AWS Certified Solutions Architect - Associate</b> | Issued Sep 2022; expired Sep 2025'),
          p(f'<link href="{MICROSOFT_TRANSCRIPT}" color="#096d76">Microsoft certification transcript</link>','small')]
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print(OUT)
