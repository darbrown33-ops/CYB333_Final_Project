# CYB 333 Final Project
# Automated Network Security Scanner

import socket
from datetime import datetime
from risk_analyzer import analyze_risks
from report_generator import generate_reports

# Common TCP ports and associated services
COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    135: "RPC",
    139: "NetBIOS",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "Remote Desktop",
    8080: "Alternative HTTP"
}


def scan_ports(target):
    """Scan common TCP ports on the local computer."""
    open_ports = []

    for port, service in COMMON_PORTS.items():
        try:
            with socket.socket(
                socket.AF_INET, socket.SOCK_STREAM
            ) as connection:

                connection.settimeout(0.5)
                result = connection.connect_ex((target, port))

                if result == 0:
                    print(f"[OPEN] Port {port}: {service}")
                    open_ports.append({
                        "port": port,
                        "service": service
                    })
                else:
                    print(f"[NOT OPEN] Port {port}: {service}")

        except OSError as error:
            print(f"Error scanning port {port}: {error}")

    return open_ports


def main():
    """Run the complete security automation workflow."""

    print("=" * 60)
    print("AUTOMATED NETWORK SECURITY SCANNER")
    print("CYB 333 Final Project")
    print("=" * 60)

    target = "127.0.0.1"
    start_time = datetime.now()

    print(f"Target: {target}")
    print(f"Scan started: {start_time}")

    # Phase 1: Network port scanning
    print("\nPHASE 1: NETWORK PORT SCANNING")
    print("-" * 60)

    open_ports = scan_ports(target)

    # Phase 2: Security risk analysis
    print("\nPHASE 2: SECURITY RISK ANALYSIS")
    print("-" * 60)

    results = analyze_risks(open_ports)

    for result in results:
        print(f"Port: {result['port']}")
        print(f"Service: {result['service']}")
        print(f"Potential Risk: {result['risk']}")
        print(f"Recommendation: {result['recommendation']}")
        print("-" * 60)

    if not results:
        print("No open ports detected.")

    # Phase 3: Automated report generation
    print("\nPHASE 3: AUTOMATED REPORT GENERATION")
    print("-" * 60)

    generate_reports(results, target)

    # Calculate risk statistics
    high_risks = sum(
        1 for result in results if result["risk"] == "HIGH"
    )

    medium_risks = sum(
        1 for result in results if result["risk"] == "MEDIUM"
    )

    low_risks = sum(
        1 for result in results if result["risk"] == "LOW"
    )

    elapsed_time = (datetime.now() - start_time).total_seconds()

    # Display final security summary
    print("\n" + "=" * 60)
    print("FINAL SECURITY SUMMARY")
    print("=" * 60)

    print(f"Target: {target}")
    print(f"Total ports checked: {len(COMMON_PORTS)}")
    print(f"Open ports found: {len(open_ports)}")
    print(f"High-risk findings: {high_risks}")
    print(f"Medium-risk findings: {medium_risks}")
    print(f"Low-risk findings: {low_risks}")
    print(f"Execution time: {elapsed_time:.2f} seconds")

    print("\nRisk levels are estimates, not confirmed vulnerabilities.")
    print("Security assessment completed successfully.")
    print("=" * 60)


if __name__ == "__main__":
    main()
