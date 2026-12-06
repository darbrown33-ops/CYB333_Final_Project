# CYB 333 Final Project
# Automated Security Report Generator

import csv
from pathlib import Path
from datetime import datetime


def generate_reports(results, target):
    """Generate CSV and text security reports."""

    # Create the reports directory if needed
    report_folder = Path(__file__).resolve().parent / "reports"
    report_folder.mkdir(exist_ok=True)

    # Generate unique filenames using a timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    csv_file = report_folder / f"security_report_{timestamp}.csv"
    text_file = report_folder / f"security_report_{timestamp}.txt"

    # Generate the CSV report
    with open(csv_file, "w", newline="", encoding="utf-8") as file:
        fields = ["port", "service", "risk", "recommendation"]

        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(results)

    # Generate the text report
    with open(text_file, "w", encoding="utf-8") as file:
        file.write("=" * 50 + "\n")
        file.write("AUTOMATED NETWORK SECURITY REPORT\n")
        file.write("CYB 333 Final Project\n")
        file.write("=" * 50 + "\n")

        file.write(f"Target: {target}\n")
        file.write(f"Report generated: {datetime.now()}\n")
        file.write(f"Open ports found: {len(results)}\n")
        file.write("-" * 50 + "\n")

        for result in results:
            file.write(f"Port: {result['port']}\n")
            file.write(f"Service: {result['service']}\n")
            file.write(f"Potential Risk: {result['risk']}\n")
            file.write(
                f"Recommendation: {result['recommendation']}\n"
            )
            file.write("-" * 50 + "\n")

        file.write(
            "Risk levels are estimates, not confirmed vulnerabilities.\n"
        )
        file.write("End of security report.\n")

    print("Reports generated successfully!")
    print(f"CSV Report: {csv_file}")
    print(f"Text Report: {text_file}")

    return csv_file, text_file


# Test the report generator independently
if __name__ == "__main__":

    sample_results = [
        {
            "port": 135,
            "service": "RPC",
            "risk": "MEDIUM",
            "recommendation": "Restrict RPC access using a firewall."
        },
        {
            "port": 445,
            "service": "SMB",
            "risk": "HIGH",
            "recommendation": "Restrict SMB access to trusted systems."
        }
    ]

    generate_reports(sample_results, "127.0.0.1")

