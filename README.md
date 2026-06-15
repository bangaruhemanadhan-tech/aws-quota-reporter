# AWS Quota Usage Reporter

A Python tool that fetches AWS service quota usage, calculates utilization percentages, flags critical thresholds, and exports reports in JSON and CSV format.

---

## What It Does

- Checks quota usage across AWS services (Bedrock, S3, SES, Lambda, EC2, etc.)
- Flags quotas as **OK / WARNING (75%) / CRITICAL (90%)**
- Prints a formatted console summary with usage bars
- Saves timestamped reports to a `reports/` folder in JSON and CSV

---

## Tech Stack

- Python 3.x
- `boto3` (for real AWS integration)
- `json`, `csv`, `os`, `datetime` (standard library)

---

## Project Structure

```
aws-quota-reporter/
├── quota_reporter.py     # Main script
├── requirements.txt      # Dependencies
├── reports/              # Auto-created output folder
│   ├── quota_report_TIMESTAMP.json
│   └── quota_report_TIMESTAMP.csv
└── README.md
```

---

## How to Run

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/aws-quota-reporter.git
cd aws-quota-reporter
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the script
```bash
python quota_reporter.py
```

### Sample Output
```
======================================================================
  AWS QUOTA USAGE REPORT — 2026-06-15 10:30
======================================================================
  SERVICE                QUOTA                               USED %  STATUS
----------------------------------------------------------------------
  Amazon Bedrock         Model invocations per minute         85.0%  WARNING
                         [#################---] 850/1000 RPM

  Amazon Bedrock         On-demand throughput accounts        93.3%  CRITICAL
                         [##################--] 2800/3000 accounts
...
======================================================================
  SUMMARY: 1 CRITICAL  |  2 WARNING  |  5 OK
======================================================================
```

---

## Real AWS Integration

Currently runs in **simulated mode** for demo purposes. To connect to real AWS:

1. Install and configure AWS CLI:
```bash
pip install boto3
aws configure   # Enter your Access Key, Secret Key, Region
```

2. In `quota_reporter.py`, replace the simulated data with:
```python
import boto3
client = boto3.client('service-quotas', region_name='us-east-1')
response = client.list_service_quotas(ServiceCode='bedrock')
```

---

## Background

Built based on hands-on experience managing AWS Bedrock L3 support, where monitoring quota thresholds across 3,000+ enterprise accounts was a daily operational need. This tool automates that monitoring workflow.

---

## Author

**Hemanadhan B M**  
AWS Bedrock L3 Support Engineer  
[LinkedIn](https://linkedin.com/in/YOUR_PROFILE) | Chennai, India

