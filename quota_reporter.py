"""
AWS Quota Usage Reporter
------------------------
Simulates fetching AWS service quota usage and generates a report.
In a real AWS environment, replace the simulated data with boto3 calls.

Author: Hemanadhan B M
Tech: Python, JSON, CSV, (boto3 for real AWS usage)
"""

import json
import csv
import os
from datetime import datetime


# ---------------------------------------------------------------
# SIMULATED DATA (replace with boto3 calls in real AWS environment)
# ---------------------------------------------------------------
SIMULATED_QUOTAS = [
    {"service": "Amazon Bedrock",      "quota_name": "Model invocations per minute",     "used": 850,  "limit": 1000, "unit": "RPM"},
    {"service": "Amazon Bedrock",      "quota_name": "On-demand throughput accounts",     "used": 2800, "limit": 3000, "unit": "accounts"},
    {"service": "Amazon S3",           "quota_name": "Buckets per account",               "used": 45,   "limit": 100,  "unit": "buckets"},
    {"service": "Amazon SES",          "quota_name": "Sending rate",                      "used": 55,   "limit": 200,  "unit": "emails/sec"},
    {"service": "AWS EventBridge",     "quota_name": "Rules per event bus",               "used": 30,   "limit": 300,  "unit": "rules"},
    {"service": "Amazon EC2",          "quota_name": "Running On-Demand Standard instances", "used": 28, "limit": 32, "unit": "vCPUs"},
    {"service": "AWS Lambda",          "quota_name": "Concurrent executions",             "used": 450,  "limit": 1000, "unit": "executions"},
    {"service": "Amazon DynamoDB",     "quota_name": "Read capacity units",               "used": 1200, "limit": 40000,"unit": "RCU"},
]


def calculate_usage_percent(used, limit):
    """Calculate usage percentage."""
    if limit == 0:
        return 0
    return round((used / limit) * 100, 2)


def get_status(percent):
    """Return status label based on usage percentage."""
    if percent >= 90:
        return "CRITICAL"
    elif percent >= 75:
        return "WARNING"
    else:
        return "OK"


def fetch_quota_data():
    """
    Fetch quota data.
    Currently returns simulated data.
    
    To connect real AWS, replace with:
        import boto3
        client = boto3.client('service-quotas', region_name='us-east-1')
        response = client.list_service_quotas(ServiceCode='bedrock')
    """
    print("[INFO] Fetching quota data (simulated mode)...\n")
    results = []
    for q in SIMULATED_QUOTAS:
        percent = calculate_usage_percent(q["used"], q["limit"])
        results.append({
            "service":     q["service"],
            "quota_name":  q["quota_name"],
            "used":        q["used"],
            "limit":       q["limit"],
            "unit":        q["unit"],
            "usage_pct":   percent,
            "status":      get_status(percent),
            "timestamp":   datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
    return results


def save_json(data, filepath):
    """Save report as JSON."""
    with open(filepath, "w") as f:
        json.dump(data, f, indent=4)
    print(f"[OK] JSON report saved → {filepath}")


def save_csv(data, filepath):
    """Save report as CSV."""
    if not data:
        return
    headers = data[0].keys()
    with open(filepath, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(data)
    print(f"[OK] CSV report saved  → {filepath}")


def print_summary(data):
    """Print a formatted summary to the console."""
    print("=" * 70)
    print(f"  AWS QUOTA USAGE REPORT — {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("=" * 70)
    print(f"  {'SERVICE':<22} {'QUOTA':<35} {'USED %':>7}  STATUS")
    print("-" * 70)

    for item in data:
        bar_filled = int(item["usage_pct"] / 5)
        bar = "[" + "#" * bar_filled + "-" * (20 - bar_filled) + "]"
        print(
            f"  {item['service']:<22} {item['quota_name']:<35} "
            f"{item['usage_pct']:>6}%  {item['status']}"
        )
        print(f"  {'':<22} {bar} {item['used']}/{item['limit']} {item['unit']}")
        print()

    critical = [i for i in data if i["status"] == "CRITICAL"]
    warning  = [i for i in data if i["status"] == "WARNING"]

    print("=" * 70)
    print(f"  SUMMARY: {len(critical)} CRITICAL  |  {len(warning)} WARNING  |  {len(data) - len(critical) - len(warning)} OK")
    print("=" * 70)

    if critical:
        print("\n  [!] CRITICAL - Immediate attention needed:")
        for item in critical:
            print(f"      - {item['service']}: {item['quota_name']} at {item['usage_pct']}%")

    if warning:
        print("\n  [~] WARNING - Monitor closely:")
        for item in warning:
            print(f"      - {item['service']}: {item['quota_name']} at {item['usage_pct']}%")


def main():
    # Create output directory
    output_dir = "reports"
    os.makedirs(output_dir, exist_ok=True)

    # Fetch data
    quota_data = fetch_quota_data()

    # Print to console
    print_summary(quota_data)

    # Save reports
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    save_json(quota_data, f"{output_dir}/quota_report_{timestamp}.json")
    save_csv(quota_data,  f"{output_dir}/quota_report_{timestamp}.csv")

    print(f"\n[DONE] Reports saved in '{output_dir}/' folder.\n")


if __name__ == "__main__":
    main()
