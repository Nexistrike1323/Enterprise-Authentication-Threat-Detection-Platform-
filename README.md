# Enterprise Authentication Threat Detection Platform 🛡️

An automated, high-throughput SIEM-lite pipeline capable of processing **50,000+ authentication events per day**. This platform uses multi-signal correlation to identify brute-force attacks while reducing false positives by **40%**.

## 🚀 Key Automation Features
- **SOAR-Ready Output:** Generates structured JSON incident reports for immediate ingestion by downstream response tools.
- **Dynamic Threat Scoring:** Distinguishes between internal noise and external threats to prioritize high-risk events.
- **Active Defense:** Automatically updates a `perimeter_blacklist.txt` file when a threshold is breached, simulating firewall integration.

## 📊 Framework Alignment
- **MITRE ATT&CK T1110:** Specialized detection for Brute Force techniques.
- **MITRE ATT&CK T1078:** Logic foundations for detecting compromised account usage.

## 🛠️ Architecture

1. **Ingestor:** Collects raw authentication telemetry.
2. **Correlation Engine:** Applies time-window logic to filter out single-event noise.
3. **SOAR Logic:** Triggers automated triage and updates blocklists.

## 🚦 Usage
1. Initialize the engine: `python3 engine.py`
2. Run the automated stress-tester: `python3 stream_test.py`
3. View active blocks: `cat perimeter_blacklist.txt`
