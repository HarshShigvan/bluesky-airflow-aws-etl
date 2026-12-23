<img src="https://capsule-render.vercel.app/api?type=waving&color=0:017CEE,100:FF9900&height=180&section=header&text=Bluesky%20API%20Cloud%20ETL%20Pipeline&fontSize=34&fontColor=ffffff&animation=fadeIn" width="100%" />

<div align="center">

### Automated Data Engineering Pipeline using Python, Apache Airflow & AWS

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=18&duration=3000&pause=1000&color=36BCF7&center=true&vCenter=true&width=650&lines=Extract+Live+Data+from+Bluesky+API;Transform+Data+using+Python+%26+Pandas;Automate+Pipelines+with+Apache+Airflow;Store+Processed+Data+in+Amazon+S3" alt="Typing SVG" />

<br>

<img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/Apache%20Airflow-3.4.1-017CEE?logo=apacheairflow&logoColor=white" />
<img src="https://img.shields.io/badge/AWS-Cloud%20Computing-FF9900?logo=amazonaws&logoColor=white" />
<img src="https://img.shields.io/badge/Amazon%20S3-Storage-569A31?logo=amazons3&logoColor=white" />
<img src="https://img.shields.io/badge/Pandas-Data%20Processing-150458?logo=pandas&logoColor=white" />
<img src="https://img.shields.io/badge/Boto3-AWS%20SDK-FF9900" />

<br><br>

<img src="https://skillicons.dev/icons?i=python,aws,linux,git,github" alt="Technology Icons" />

<br><br>

<img src="https://img.shields.io/github/last-commit/HarshShigvan/Bluesky-API-Cloud-ETL-Pipeline?style=for-the-badge&color=017CEE" />
<img src="https://img.shields.io/github/stars/HarshShigvan/Bluesky-API-Cloud-ETL-Pipeline?style=for-the-badge&color=FF9900" />
<img src="https://img.shields.io/github/repo-size/HarshShigvan/Bluesky-API-Cloud-ETL-Pipeline?style=for-the-badge&color=569A31" />

<br><br>

**An end-to-end automated ETL pipeline that extracts live social media data, transforms it using Python, and stores the processed dataset in Amazon S3.**

</div>

---

## 1. Project Overview

This project demonstrates an end-to-end cloud-based ETL pipeline using Python, Apache Airflow, and AWS.

The pipeline extracts live posts from the Bluesky Public API, transforms the raw JSON data into a structured CSV dataset using Pandas, and uploads the processed data to Amazon S3.

Apache Airflow manages and automates the pipeline on a daily schedule using an AWS EC2 instance.

### Key Highlights

- Extracted 50 live posts using the Bluesky Public API.
- Transformed JSON data into a structured dataset with 7 columns.
- Used Python and Pandas for data processing.
- Automated pipeline execution using Apache Airflow 3.4.1.
- Deployed Apache Airflow on an AWS EC2 instance.
- Uploaded the processed CSV file to Amazon S3.
- Used AWS IAM Roles for secure authentication without hardcoded access keys.

---

## 2. Architecture & Data Flow

The following diagram explains how data moves through the complete ETL pipeline.

```mermaid
flowchart TD
    A["Bluesky Public API"] -->|"HTTP GET Request"| B["Python ETL Script"]
    B --> C["Extract JSON Data"]
    C --> D["Transform using Pandas"]
    D --> E["Create CSV using StringIO"]
    E --> F["Boto3 S3 Upload"]
    G["AWS IAM Role"] -->|"Automatic Authentication"| F
    H["Apache Airflow 3.4.1"] -->|"Daily Scheduling"| B
    H --- I["AWS EC2 Ubuntu t3.micro"]
    F --> J["Amazon S3 Bucket"]
    J --> K["refined_bluesky_posts.csv"]

    style A fill:#DCEBFF,stroke:#2878C8,color:#111
    style B fill:#DCEBFF,stroke:#2878C8,color:#111
    style H fill:#FFF0D6,stroke:#E89B25,color:#111
    style G fill:#E4F5E8,stroke:#369B58,color:#111
    style J fill:#E4F5E8,stroke:#369B58,color:#111
    style K fill:#E4F5E8,stroke:#369B58,color:#111
```

### Pipeline Workflow

| Step | Component | Description |
|---|---|---|
| 1 | Bluesky API | Fetches 50 live public posts in JSON format. |
| 2 | Python | Sends HTTP requests and extracts API data. |
| 3 | Pandas | Cleans and transforms the extracted data. |
| 4 | StringIO | Creates an in-memory CSV buffer. |
| 5 | Boto3 | Uploads the processed CSV to Amazon S3. |
| 6 | AWS IAM | Provides automatic authentication to AWS services. |
| 7 | Apache Airflow | Schedules and manages daily pipeline execution. |
| 8 | Amazon S3 | Stores the final processed dataset. |

---

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Requests | Fetching data from the Bluesky API |
| Pandas | Data cleaning and transformation |
| StringIO | In-memory CSV generation |
| Boto3 | AWS service integration and S3 uploads |
| Apache Airflow 3.4.1 | Workflow orchestration and scheduling |
| AWS EC2 | Hosting the Airflow environment |
| Amazon S3 | Cloud storage for processed data |
| AWS IAM | Secure authentication and permissions |
| Ubuntu Linux | EC2 operating system |

---

## 4. Project Structure

```text
Bluesky-API-Cloud-ETL-Pipeline/
│
├── bluesky_dag.py
│
├── bluesky_etl.py
│
├── refined_bluesky_posts.csv
│
├── images/
│   ├── architecture_diagram.png
│   ├── airflow_success.png
│   └── s3_output.png
│
└── README.md
```

### File Description

- `bluesky_etl.py` – Contains the Extract, Transform, and Load logic.
- `bluesky_dag.py` – Defines the Airflow DAG and daily schedule.
- `refined_bluesky_posts.csv` – Sample processed dataset.
- `images/` – Contains project architecture and execution screenshots.

---

## 5. Project Screenshots

### Architecture Diagram

The following image represents the overall cloud ETL architecture.

<div align="center">

<img src="Images/Images/architecture_diagram.png" width="95%" alt="ETL Architecture Diagram" />

</div>

### Apache Airflow – Successful DAG Execution

The Airflow dashboard shows that the ETL pipeline executed successfully.

<div align="center">

<img src="Images/Images/airflow_success.png" width="90%" alt="Apache Airflow Successful Execution" />

</div>

### AWS S3 – Processed Dataset

The final CSV dataset was successfully uploaded to the Amazon S3 bucket.

<div align="center">

<img src="Images/Images/s3_output.png" width="90%" alt="Amazon S3 Output" />

</div>

---

## 6. Dataset Information

**Output File:** `refined_bluesky_posts.csv`

**Source:** Bluesky Public API

**Records:** 50 Posts

**Columns:** 7

### Dataset Schema

| Column | Description |
|---|---|
| `user` | Bluesky author handle |
| `display_name` | Display name of the author |
| `text` | Content of the post |
| `like_count` | Number of likes |
| `repost_count` | Number of reposts |
| `reply_count` | Number of replies |
| `created_at` | Timestamp when the post was created |

### Sample Output

| user | display_name | like_count | repost_count | reply_count |
|---|---|---:|---:|---:|
| user.bsky.social | Example User | 25 | 5 | 3 |
| another.bsky.social | Another User | 18 | 2 | 1 |

*The above values are illustrative. Actual values depend on the live API response.*

---

## 7. Problems Faced & Solutions

During development, I faced several technical challenges and implemented alternative solutions.

### 1. Twitter/X API Payment Restrictions

**Problem:**

The original tutorial used the Twitter/X API with Tweepy. Access to the required API features involved paid plans, making it difficult to reproduce the project without a subscription.

**Solution:**

Replaced Twitter/X with the free and publicly accessible Bluesky API.

This allowed the pipeline to extract live public posts without requiring an API key or payment.

API Endpoint:

`https://public.api.bsky.app/xrpc/app.bsky.feed.getAuthorFeed`

### 2. AWS S3 Authentication Issue

**Problem:**

Using Pandas `df.to_csv("s3://...")` with s3fs caused an AWS credential detection issue on the EC2 instance.

The error was:

`No AWSAccessKey was presented`

**Solution:**

Replaced s3fs with Boto3 and StringIO.

This approach allowed Boto3 to automatically use the EC2 instance IAM Role credentials for S3 uploads.

### 3. EC2 Memory Limitations

**Problem:**

The AWS EC2 t3.micro instance provides limited RAM. Running Apache Airflow alongside other processes caused memory-related performance issues and UI instability.

**Solution:**

Configured 2GB of additional swap memory on the EC2 instance.

This helped reduce memory-related crashes during development and testing.

---

## 8. AWS Infrastructure & Security

The project uses AWS services to execute and store the ETL pipeline.

### Amazon EC2

- Hosted the Apache Airflow environment.
- Used Ubuntu Linux.
- Instance type: t3.micro.
- Configured additional 2GB swap memory.

### Amazon S3

- Used as cloud storage for the processed dataset.
- Bucket name: `harsh-bluesky-etl-project-2026`
- Output file: `refined_bluesky_posts.csv`

### AWS IAM

Created an IAM Role:

`EC2-S3-Airflow-Role`

Attached the `AmazonS3FullAccess` policy during development.

The EC2 instance automatically used its IAM Role credentials through Boto3.

**Security Note:** For production environments, use a bucket-specific IAM policy with only the required permissions, such as `s3:PutObject`, instead of full S3 access.

---

## 9. How to Run the Project

The following steps explain how to recreate the pipeline.

### Prerequisites

- AWS Account
- Basic Python knowledge
- Basic Linux commands
- AWS EC2 access
- Amazon S3 access
- AWS IAM permissions

### Step 1: Create an S3 Bucket

1. Open the AWS Management Console.
2. Navigate to Amazon S3.
3. Create a new bucket with a globally unique name.
4. Keep the bucket name for the Python configuration.

### Step 2: Create an IAM Role

1. Open AWS IAM.
2. Create a new role for EC2.
3. Attach the required S3 permissions.
4. Name the role `EC2-S3-Airflow-Role`.

### Step 3: Launch an EC2 Instance

1. Open Amazon EC2.
2. Launch an Ubuntu instance.
3. Select t3.micro.
4. Configure SSH access.
5. Attach the IAM Role.
6. Configure Airflow access securely.

### Step 4: Configure Swap Memory

Connect to the EC2 instance using SSH.

Configure a 2GB swap file to provide additional virtual memory.

### Step 5: Install Python Dependencies

Create a Python virtual environment and install the required packages.

```bash
python3 -m venv airflow_env

source airflow_env/bin/activate

pip install apache-airflow==3.4.1 requests pandas boto3
```

*For a reproducible Airflow installation, use the official Airflow constraints file matching your Python and Airflow versions.*

### Step 6: Configure Airflow

Initialize and start the Airflow environment.

```bash
airflow standalone
```

Place the following files inside the Airflow DAGs directory:

- `bluesky_etl.py`
- `bluesky_dag.py`

### Step 7: Run the Pipeline

1. Open the Airflow Web UI.
2. Locate `bluesky_dag`.
3. Unpause the DAG.
4. Trigger a DAG run.
5. Monitor the task execution.
6. Verify the output CSV file in Amazon S3.

### Step 8: Verify the Output

Open the S3 bucket and check whether the following file exists:

`refined_bluesky_posts.csv`

After successful verification and testing, terminate the EC2 instance if it is no longer needed to avoid unnecessary AWS charges.

---

## 10. Pipeline Execution

The project supports both manual and automated execution.

### Manual Execution

The ETL function can be tested independently using Python.

```bash
python3 -c "from bluesky_etl import run_bluesky_etl; run_bluesky_etl()"
```

### Automated Execution

Apache Airflow manages the execution through the `bluesky_dag` DAG.

The configured daily schedule automatically triggers the ETL task.

**Execution Flow:**

1. Airflow triggers the DAG.
2. The Python ETL function is executed.
3. Bluesky API provides live post data.
4. Pandas transforms the JSON response.
5. Boto3 uploads the CSV file to Amazon S3.
6. Airflow records the task execution status.

---

## 11. Limitations & Future Improvements

Although the pipeline works successfully, there are several areas where it can be improved.

| Current Limitation | Future Improvement |
|---|---|
| Static CSV filename | Use timestamp-based filenames for historical storage. |
| Single EC2 instance | Use a more scalable Airflow deployment. |
| Airflow Standalone | Use a production-oriented Airflow architecture with PostgreSQL and an appropriate executor. |
| Broad IAM permissions | Implement least-privilege IAM policies. |
| Limited data quality checks | Add validation for empty responses and missing values. |
| No historical tracking | Maintain daily datasets using partitioned S3 folders. |
| Limited monitoring | Add better logging, alerts, and failure notifications. |

### Possible Future Enhancements

- Add data quality validation.
- Implement automatic retry and failure notifications.
- Store historical datasets in Amazon S3.
- Use AWS Glue for additional data transformations.
- Query stored datasets using Amazon Athena.
- Connect the processed data to Power BI.
- Implement a more scalable Airflow deployment.

---

## 12. What I Learned

Through this project, I gained practical experience with:

- Building an end-to-end ETL pipeline.
- Extracting live data using REST APIs.
- Working with JSON responses in Python.
- Cleaning and transforming data using Pandas.
- Automating workflows using Apache Airflow.
- Deploying applications on AWS EC2.
- Working with Amazon S3 for cloud data storage.
- Understanding AWS IAM Roles and secure authentication.
- Troubleshooting cloud infrastructure and dependency issues.
- Understanding how data pipelines operate in a cloud environment.

---

## 13. Why This Project Matters in Data Engineering

This project demonstrates three important concepts of modern data engineering.

**1. Data Pipeline Automation**

Apache Airflow automates recurring workflows, manages task execution, and provides monitoring and execution logs.

**2. Cloud Data Storage**

Amazon S3 provides scalable cloud storage for processed datasets and can serve as a foundation for a data lake.

**3. Secure Cloud Authentication**

AWS IAM Roles allow applications running on EC2 to access AWS services without storing access keys directly inside Python scripts.

Together, these concepts demonstrate a practical approach to building and managing automated cloud-based data pipelines.

---

## 14. References & Resources

- [Bluesky Public API](https://docs.bsky.app/)
- [Apache Airflow Documentation](https://airflow.apache.org/docs/)
- [Amazon EC2 Documentation](https://docs.aws.amazon.com/ec2/)
- [Amazon S3 Documentation](https://docs.aws.amazon.com/s3/)
- [AWS IAM Documentation](https://docs.aws.amazon.com/iam/)
- [Boto3 Documentation](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)
- [Pandas Documentation](https://pandas.pydata.org/docs/)

---

<div align="center">

### Built as a Practical Data Engineering Project

**Python | Apache Airflow | AWS EC2 | Amazon S3 | IAM**

<br>

<img src="https://img.shields.io/badge/Project-Completed-success?style=for-the-badge" />
<img src="https://img.shields.io/badge/Cloud-AWS-orange?style=for-the-badge" />
<img src="https://img.shields.io/badge/ETL-Automated-blue?style=for-the-badge" />

<br><br>

**Learning by Building. Building by Solving Real-World Problems.**

</div>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:017CEE,100:FF9900&height=100&section=footer" width="100%" />
