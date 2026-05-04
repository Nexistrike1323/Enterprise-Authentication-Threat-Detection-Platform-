# Operational Cautions & SOC Guidelines ⚠️

### 1. Permission Requirements
The engine requires read access to system logs (e.g., `/var/log/auth.log`). In production, use a dedicated service account with minimal necessary privileges (RBAC).

### 2. False Positive Management
While the correlation engine reduces noise by 40%, "Service Accounts" and "Internal Scanners" should be added to the `whitelist` in `engine.py` to prevent accidental lockouts of critical infrastructure.

### 3. Resource Consumption
Processing 50K+ events per day is memory-efficient due to the `defaultdict` caching, but on low-RAM environments, the correlation window (`self.window`) should be tuned to prevent memory bloat.

### 4. Legal & Ethical Use
This platform is intended for authorized security monitoring only. Automated blacklisting should be tested in a "Dry Run" mode before connecting to live edge firewalls.
