A lightweight Laboratory Information Management System (LIMS) designed for bioanalytical and clinical laboratories, built with Python, Streamlit, and SQLite.

This application tracks Programs → Projects → Samples, supports role-based access (Admin / Analyst), and implements freeze–thaw tracking aligned with real bioanalytical workflows.

🚀 Features
🔐 User Roles

Admin

Upload sample receipt CSVs

Reset system data

View dashboard and metrics

Analyst

Upload analyzed sample CSVs

Trigger freeze–thaw tracking

View dashboard and metrics

Secure password hashing using passlib

🧪 Sample Lifecycle

Program → Project → Sample hierarchy

Sample statuses:

RECEIVED

ANALYZED

❄️ Freeze–Thaw Tracking (Inspection-Safe Logic)

Freeze–thaw count is driven only by analysis events:

Scenario	Freeze–Thaw Count
Sample analyzed first time	1
Sample re-analyzed	+1
Page refresh / rerun	No change
Dashboard view	No change

This mirrors real bioanalytical handling and prevents accidental over-counting.

📊 Dashboard

Live metrics:

Total samples

Received samples

Analyzed samples

Total freeze–thaw events

Filter samples by Project

Download CSVs:

Received samples

Analyzed samples

Table index starts from 1 (lab-friendly)

📁 CSV-Driven Workflow
Sample Receipt CSV (Admin)
sample_id,program,project,analyte
SMP001,Genomics,ProjectA,DNA
SMP002,Genomics,ProjectA,RNA

Analyzed Samples CSV (Analyst)
sample_id
SMP001
SMP001
SMP002


Each appearance of a sample in the analysis CSV represents one analysis event.

🛠 Tech Stack

Python 3.10+

Streamlit – UI framework

SQLite – lightweight embedded database

Pandas – CSV handling

Passlib – secure password hashing

📂 Project Structure
bio_lims_project/
│
├── app.py              # Streamlit UI
├── services.py         # Business logic
├── dashboard.py        # Metrics & downloads
├── auth.py             # Authentication
├── database.py         # DB connection & schema
├── init_db.py          # DB initialization
├── create_users.py     # Create default users
├── requirements.txt
├── README.md
│
├── data/
│   └── lims.db         # SQLite database (ignored by git)
│
├── venv/               # Virtual environment (ignored by git)
└── .gitignore

⚙️ Setup Instructions (Windows)
1️⃣ Clone Repository
git clone https://github.com/<your-username>/bioanalytical-mini-lims.git
cd bioanalytical-mini-lims

2️⃣ Create Virtual Environment
python -m venv venv
.\venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Initialize Database & Users
python init_db.py
python create_users.py


Default users:

Admin: admin / admin123

Analyst: analyst / analyst123

5️⃣ Run Application
python -m streamlit run app.py

🔄 Resetting the System

Admin users can:

Use the Reset System button in the UI, or

Delete data/lims.db and re-run:

python init_db.py
python create_users.py

🔒 Security Notes

Passwords are hashed (PBKDF2)

Database file is excluded from Git

Role-based access enforced in UI

⚠️ This is a training / internal lab tool. For regulated production use, additional controls (audit trail, signatures, backups) are required.

📈 Future Enhancements (Planned)

Analysis event audit trail (who / when)

Electronic signatures

Sample locking after approval

Program-level dashboards

Docker deployment

IQ / OQ / PQ validation documentation

📜 License

Internal use / educational project.
Customize freely for internal laboratory workflows.

🙌 Acknowledgement

Built as a Mini-LIMS learning and prototyping system for bioanalytical labs, focusing on correctness, simplicity, and inspection-friendly logic.
