# CYB 333 Final Project
# Automated Security Risk Analyzer

# Potential risk classifications for common ports
RISK_LEVELS = {
    21: ("HIGH", "Consider using SFTP instead of FTP."),
    22: ("MEDIUM", "Use strong SSH authentication."),
    23: ("HIGH", "Replace Telnet with SSH."),
    25: ("MEDIUM", "Review SMTP security settings."),
    53: ("MEDIUM", "Restrict unauthorized DNS access."),
    80: ("MEDIUM", "Use HTTPS when possible."),
    135: ("MEDIUM", "Restrict RPC access using a firewall."),
    139: ("HIGH", "Restrict unnecessary NetBIOS access."),
    443: ("LOW", "Maintain valid TLS certificates."),
    445: ("HIGH", "Restrict SMB access to trusted systems."),
    3306: ("HIGH", "Restrict database access."),
    3389: ("HIGH", "Secure Remote Desktop access."),
    8080: ("MEDIUM", "Review web service configuration.")
}


def analyze_risks(open_ports):
    """Assign potential risk levels to detected ports."""
    analyzed_results = []

    for entry in open_ports:
        port = entry["port"]
        service = entry["service"]

        risk, recommendation = RISK_LEVELS.get(
            port,
            ("UNKNOWN", "Manually investigate this service.")
        )

        analyzed_results.append({
            "port": port,
            "service": service,
            "risk": risk,
            "recommendation": recommendation
        })

    return analyzed_results


# Test the risk analyzer independently
if __name__ == "__main__":

    sample_ports = [
        {"port": 135, "service": "RPC"},
        {"port": 445, "service": "SMB"}
    ]

    print("=" * 50)
    print("AUTOMATED SECURITY RISK ANALYZER")
    print("=" * 50)

    results = analyze_risks(sample_ports)

    for result in results:
        print(f"Port: {result['port']}")
        print(f"Service: {result['service']}")
        print(f"Potential Risk: {result['risk']}")
        print(f"Recommendation: {result['recommendation']}")
        print("-" * 50)

