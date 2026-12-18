# 🛡️ Blue Team Automation Bot

A modular, Discord-based security operations and ChatOps platform built with Python. Designed to support incident tracking, simulated threat intelligence lookups, system monitoring, security audit logging, and automated defensive response workflows.

---

## 📖 Project Overview

The **Blue Team Automation Bot** explores how ChatOps can support security operations by bringing selected defensive workflows into a centralized communication platform.

Rather than requiring analysts to switch between multiple interfaces for every task, the bot provides command-driven access to security utilities through Discord.

The project demonstrates how a modular Python application can support:

- Security alert monitoring and operational visibility.
- Incident creation and tracking.
- Simulated threat intelligence lookups.
- Centralized activity and audit logging.
- Automated handling of EICAR antivirus test strings.

The objective is to demonstrate practical security automation concepts while exploring how communication platforms can complement traditional SOC tools.

## 🚀 Core Features

### 1. Modular Architecture

Built using the `discord.py` framework and Python Cogs to separate functionality into independent modules.

This architecture supports:
- Modular feature development.
- Easier maintenance and troubleshooting.
- Separation of incident, alert, and threat intelligence functionality.
- Future integration with external security platforms.

### 2. Threat Intelligence (TIP)

Provides simulated reputation lookups for security indicators, including:

- IP addresses
- Domains
- Malware-related indicators

The simulated intelligence workflow demonstrates:
- Confidence scoring.
- Indicator categorization.
- Threat classification.
- Command-driven analyst interaction.

**Implementation note:** These results are simulated and should not be represented as verified intelligence from live threat feeds or reputation services.

### 3. Incident Management

Provides command-driven incident tracking functionality.

Documented capabilities include:
- Unique incident identifiers.
- Incident categorization.
- Response workflow tracking.
- Audit logging of bot activity.

This functionality demonstrates how a lightweight ChatOps interface can support incident documentation and analyst coordination.

### 4. Automated Audit Logging

Bot activity is recorded in a centralized log file:

```text
logs/bot.log
```

Logging supports:
- Operational troubleshooting.
- Activity review.
- Incident workflow traceability.
- Security auditing.

The log provides an additional record of application activity. It should not be treated as tamper-proof evidence storage.

### 5. Automated Defensive Response

Includes logic designed to detect and quarantine EICAR antivirus test strings.

The EICAR test string is a standardized, harmless test artifact used to evaluate antivirus detection workflows. It is not live malware.

This feature demonstrates:
- Test-string detection.
- Automated response logic.
- Quarantine workflow concepts.
- Defensive automation using Python.

Quarantine behavior should be evaluated in an isolated test directory, with clear handling of file permissions, duplicate filenames, and failed operations.

---

## 🛠️ Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python 3.13 |
| Discord Framework | discord.py |
| Operating Environment | Kali Linux / WSL |
| Configuration | python-dotenv |
| Application Architecture | Python Cogs |
| Logging | Python logging module |
| Automation | Python-based defensive workflows |

## 📁 Repository Structure

```text
Discord-Bot/
├── bot.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
├── logs/
│   └── .gitkeep
│
└── modules/
    ├── alerts.py
    ├── incident.py
    └── threatintel.py
```

### Directory Breakdown

| File / Directory | Purpose |
|---|---|
| `bot.py` | Main application entry point and bot initialization. |
| `requirements.txt` | Python project dependencies. |
| `.env.example` | Example environment-variable configuration. |
| `.gitignore` | Excludes secrets, virtual environments, and generated files. |
| `logs/` | Stores application audit and operational logs. |
| `modules/alerts.py` | Alert monitoring and system-status functionality. |
| `modules/incident.py` | Incident tracking and response workflow commands. |
| `modules/threatintel.py` | Simulated threat intelligence and indicator lookups. |

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/Discord-Bot.git
cd Discord-Bot
```

### 2. Create a Python Virtual Environment

```bash
python3 -m venv .venv
```

### 3. Activate the Environment

**Linux / Kali Linux / WSL**

```bash
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a local `.env` file:

```env
DISCORD_TOKEN=YOUR_DISCORD_BOT_TOKEN
```

Never commit the actual `.env` file or expose the bot token in screenshots, logs, or source code.

### 6. Launch the Bot

```bash
python bot.py
```

Example startup output:

```text
Loaded modules.alerts
Loaded modules.incident
Loaded modules.threatintel
Logged in as Bot Blue Team
```

Actual startup messages depend on the application's logging and module-loading implementation.

---

## 🧠 Example Bot Commands

The following examples illustrate the command interface documented for the project.

| Command | Purpose |
|---|---|
| `!alerts` | Access alert-monitoring functionality. |
| `!incident phishing` | Initiate an incident workflow for a phishing-related event. |
| `!threatintel 8.8.8.8` | Perform a simulated indicator reputation lookup. |

These examples describe the intended command behavior; they do not imply that the bot is connected to a production SIEM or live threat intelligence provider.

## 🔒 Security Considerations

- **Credential Protection:** Store Discord credentials in environment variables and exclude `.env` from version control.
- **Least Privilege:** Grant the Discord bot only the permissions and intents required for its functionality.
- **Input Validation:** Validate user-supplied indicators and incident descriptions before processing.
- **Auditability:** Record relevant bot actions and operational errors.
- **Safe Quarantine:** Restrict file-handling operations to explicitly configured test directories.
- **Testing Isolation:** Use harmless EICAR test artifacts and controlled test environments.
- **Secret Hygiene:** Rotate exposed credentials immediately and avoid printing secrets in application logs.

## 📸 Screenshots & Evidence

Add screenshots documenting the application's actual behavior:

```text
assets/
└── screenshots/
    ├── bot-startup.png
    ├── alert-monitoring.png
    ├── incident-workflow.png
    ├── threatintel-lookup.png
    └── eicar-quarantine-test.png
```

Recommended evidence includes:
- Successful bot initialization.
- Alert-monitoring command output.
- Incident creation and tracking.
- Simulated threat intelligence results.
- EICAR test-string detection and quarantine results.

Only include screenshots that reflect functionality you have actually tested.

## 🗺️ Future Development

Potential improvements include:

- **SIEM Integration:** Stream alerts from Wazuh or the Elastic Stack into Discord.
- **Live Threat Intelligence:** Connect to external reputation services and validated threat intelligence feeds.
- **MITRE ATT&CK Mapping:** Associate relevant incidents and indicators with ATT&CK techniques.
- **Case Management:** Add persistent incident storage, status updates, and investigation notes.
- **Analyst Dashboard:** Build a web interface for incident visibility and operational metrics.
- **Response Integrations:** Introduce controlled response actions with approval gates and execution auditing.
- **Recovery Workflows:** Add documented restoration, validation, and post-incident recovery procedures.

## 📚 NIST Cybersecurity Framework 2.0 Alignment

This project primarily supports the **Respond (RS)** function.

| CSF Function | Relationship |
|---|---|
| **Govern (GV)** | Potential future alignment through documented bot permissions, operational policies, and automation governance. |
| **Identify (ID)** | Supports basic visibility into reported alerts and security indicators. |
| **Protect (PR)** | Demonstrates defensive handling of test artifacts and credential-protection practices. |
| **Detect (DE)** | Supports alert monitoring and test-string detection workflows. |
| **Respond (RS)** | Primary alignment: incident tracking, response workflow support, and defensive automation. |
| **Recover (RC)** | Future alignment through restoration and post-incident recovery functionality. |

## 🎓 Learning Outcomes

This project explores the practical relationship between Python automation, Discord-based ChatOps, and security operations.

It demonstrates how modular software design can support incident documentation, analyst communication, alert visibility, and controlled defensive response workflows.

**Key takeaway:** ChatOps does not replace a SIEM or an incident-response platform. It can provide an additional interface that helps analysts interact with security workflows and coordinate defensive actions.

---

## 👤 Author

**Brandon Gregg**

Cybersecurity | Blue Team | SOC Automation | Python
