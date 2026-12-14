---
title: GitHub - antoniaci/blackbird: An OSINT tool to search for accounts by username and email in social networks. · GitHub
url: https://github.com/antoniaci/blackbird
date: 
site: github
model: gemma3:12b
summarized_at: 2026-12-14T15:31:57.359316
---

# GitHub - antoniaci/blackbird: An OSINT tool to search for accounts by username and email in social networks. · GitHub

# Blackbird: OSINT Tool Summary

Blackbird is an OSINT (Open Source Intelligence) tool designed for searching accounts by username and email across a wide range of social networks, enhanced with free AI-powered profiling.

## Key Features and Functionality

*   **Comprehensive Search:** Searches over 600 platforms for usernames and email addresses.
*   **AI-Powered Profiling:**  Offers free AI analysis of user profiles, providing behavioral and technical insights based on the sites where a username or email is found.  No sensitive data is shared; only site names are transmitted.
*   **Accuracy:** Integrates with the WhatsMyName project to minimize false positives and improve result quality.
*   **Export Options:**  Supports exporting results to PDF and CSV formats.
*   **CLI Interface:**  Operates through a command-line interface (CLI) for automated analysis.
*   **Smart Filters:** Includes smart filters for refining search results.

## Setup and Usage

*   **Installation:**
    *   Clone the repository from GitHub: `git clone https://github.com/p1ngul1n0/blackbird`
    *   Install dependencies: `pip install -r requirements.txt`
    *   Alternatively, use OTinstaller: `pipx install otinstaller`, `otinstaller init`, `otinstaller install blackbird`
*   **Usage Examples:**
    *   Search by username: `python blackbird.py --username johndoe`
    *   Search by email: `python blackbird.py --email johndoe@example.com`
    *   Export results to PDF: `python blackbird.py --email --pdf`
    *   Enable AI analysis: `python blackbird.py --username johndoe --ai`
    *   Generate an AI API key: `python blackbird.py --setup-ai`

## Additional Information

*   **Documentation:**  Detailed information and further instructions are available in the project's documentation.
*   **Developer:** Lucas Antoniaci
*   **WhatsMyName Integration:**  Leverages the WhatsMyName project for accurate reverse username searches.
*   **Disclaimer:** The tool is intended for educational purposes only. The author is not liable for any damages resulting from its use. Users assume all responsibility for any data loss, system crashes, or compromises caused by the tool.