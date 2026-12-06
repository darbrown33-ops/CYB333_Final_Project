# Automated Network Security Scanner

## CYB 333 Final Project

### Project Overview

The Automated Network Security Scanner is a Python-based
security automation application designed to identify open
TCP ports, classify potential security risks, and generate
automated security reports.

The project demonstrates how Python can automate repetitive
cybersecurity assessment and reporting tasks.

## Project Objectives

- Automate common TCP port scanning.
- Identify potentially risky network services.
- Classify potential security risks.
- Provide security recommendations.
- Generate CSV and text security reports.
- Demonstrate secure software development practices.

## Features

- Scans 13 common TCP ports.
- Identifies open TCP ports.
- Labels common services associated with port numbers.
- Classifies potential risks as HIGH, MEDIUM, or LOW.
- Provides security recommendations.
- Automatically generates timestamped reports.
- Displays execution time and security statistics.
- Includes basic exception handling.

## Technologies Used

- Python 3.13
- Visual Studio Code
- GitHub
- ChatGPT
- Windows PowerShell

## Project Structure

    CYB333_Final_Project/
    |-- security_scanner.py
    |-- risk_analyzer.py
    |-- report_generator.py
    |-- README.md
    |-- .gitignore
    |-- reports/
    |-- screenshots/

## Module Descriptions

### security_scanner.py

Scans common TCP ports on the local computer and
coordinates the complete security automation workflow.

### risk_analyzer.py

Uses predefined security rules to classify potential
risks and provide recommendations for detected ports.

### report_generator.py

Generates timestamped CSV and text reports containing
security findings and recommendations.

## Requirements

- Python 3.13 recommended
- Windows, macOS, or Linux
- Terminal or command prompt

The project uses Python standard library modules:

- socket
- datetime
- csv
- pathlib

No external Python packages or API keys are required.

## Installation and Usage

1. Download or clone this GitHub repository.
2. Open the project folder in Visual Studio Code.
3. Open a terminal in the project directory.
4. Run the following command on Windows:

       py security_scanner.py

   On systems using the python3 command:

       python3 security_scanner.py

5. Review the security summary in the terminal.
6. Open the reports folder to review generated reports.

## Individual Module Testing

The risk analyzer and report generator can also be
tested independently using sample data.

    py risk_analyzer.py
    py report_generator.py

## Demonstration Results

The integrated application was successfully tested
on December 6, 2026, using localhost.

- Target: 127.0.0.1
- Total ports checked: 13
- Open ports detected: 2
- High-risk findings: 1
- Medium-risk findings: 1
- Low-risk findings: 0
- Execution time: 5.77 seconds

Results may vary depending on the computer's
configuration and running services.

## Security and Ethical Considerations

This application was developed for educational
and defensive cybersecurity purposes.

The default scanning target is localhost (127.0.0.1).

Network scanning should only be performed on systems
that the user owns or has permission to assess.

Risk classifications are rule-based estimates and
do not confirm the existence of vulnerabilities.

Service names are inferred from common port assignments.
The application does not verify service versions or
external network accessibility.

The .gitignore file helps prevent sensitive information,
generated reports, and private screenshots from being
uploaded to GitHub.

## AI-Assisted Development

ChatGPT was used to assist with:

- Project planning
- Python code development
- Code documentation
- Troubleshooting
- Module integration
- Project documentation

The application was executed and tested locally
to verify its functionality.

## Future Enhancements

- Graphical user interface
- Configurable authorized scanning targets
- Custom port selection
- Improved risk assessment
- PDF report generation
- Historical scan comparisons
- Automated security notifications

## Author

Al-Tariq Darrell Brown

CYB 333 Final Project

December 2026
