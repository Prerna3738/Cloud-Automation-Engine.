# Cloud-Native System Automation & Infrastructure Pipeline
**Focus:** IT Operations | Cloud Security | Infrastructure Observability

## 📌 Project Overview
This project demonstrates a production-grade automation engine designed to orchestrate the ingestion of system logs into a cloud environment. Moving beyond simple scripts, this repository highlights **Enterprise IT Infrastructure** skills, including secure cloud authentication (IAM), automated error handling, and persistent system health monitoring.



## 🛠 Tech Stack
* **Language:** Python 3.x
* **Cloud Infrastructure:** Google Cloud Platform (BigQuery)
* **Security & IAM:** Service Account Authentication (JSON keys)
* **DevOps Tools:** Git, GitHub, Python Logging Framework
* **Data Handling:** JSON, Pandas

## 🚀 Professional IT Features
* **Secure Cloud Integration:** Implements **GCP Service Accounts** using the "Principle of Least Privilege" to ensure secure, non-interactive database access.
* **System Observability:** Features a robust **logging framework** that generates a persistent audit trail (`system.log`). This allows for rapid troubleshooting and root-cause analysis of system failures.
* **Automated Data Validation:** Engineered a validation layer to identify and quarantine corrupted JSON records, ensuring **100% data integrity** before cloud ingestion.
* **Infrastructure Mindset:** Designed with modular Python classes and a configuration-driven approach to ensure the pipeline is scalable and maintainable by IT teams.

## ⚙️ Infrastructure Provisioning (GCP)
To deploy this system, the following cloud resources must be provisioned in the Google Cloud Console:

1. **Identity & Access Management (IAM):**
   - Create a Service Account with the `BigQuery Data Editor` role.
   - Generate and download a JSON private key for secure authentication.
2. **Storage Layer (BigQuery):**
   - **Dataset:** `it_operations` (Configured with regional data residency).
   - **Table:** `system_logs` utilizing a pre-defined schema:
     - `event` (STRING): Type of system action.
     - `status` (STRING): Success/Failure state.
     - `user` (STRING): Originating service or user ID.



## 🚀 Setup & Execution
### 1. Environment Configuration
Clone the repository and install the required dependencies:
```bash
git clone [https://github.com/Prerna3738/Cloud-Automation-Engine.git](https://github.com/Prerna3738/Cloud-Automation-Engine.git)
cd Cloud-Automation-Engine
pip install -r requirements.txt

## 🔐 Authentication & Security
This project uses **Service Account Key** authentication to interact with Google Cloud Platform. 

### Security Best Practices Implemented:
* **Principle of Least Privilege:** The service account is restricted to the `BigQuery Data Editor` role, limiting access to only what is necessary for the script to function.
* **Credential Masking:** The `credentials.json` file is explicitly excluded from version control using a `.gitignore` file to prevent security breaches and unauthorized cloud access.
* **Non-Interactive Auth:** The pipeline uses a JSON key file, allowing the automation to run on a schedule without requiring a manual user login.

Run the Engine

Run the automation script to process logs and push to BigQuery:

Bash
python engine.py

Project Structure
engine.py: Core automation logic and cloud connector.

generate_data.py: Script to simulate real-world system log generation.

system.log: Automatically generated audit trail (Observability).

requirements.txt: List of dependencies for environment reproducibility.

🛡 Security & Compliance
Credential Safety: The credentials.json file is explicitly listed in .gitignore to prevent accidental exposure of cloud keys.

Data Governance: Regional data locality was selected during GCP setup to comply with standard data sovereignty and compliance requirements.