# 📁 Automated Daily Folder Backup (Python)

**Author:** Luis Fernando Agamez Atehortua  
**Role:** Software Engineer  

## 🧠 Overview

This Python script automates the process of **copying a folder once per day** into a destination directory, creating a **date-stamped backup folder** (YYYY-MM-DD).  
It is designed to run continuously as a lightweight background service.

This is useful for:
- Daily local backups  
- Versioned folder snapshots  
- Simple automation without cron (Windows-friendly)  

---

## ⚙️ How It Works

- The script uses the `schedule` library to run **once per day at a fixed time**
- Each run:
  - Takes the current date
  - Creates a folder with that date inside the destination directory
  - Copies the entire source folder into it
- If the folder already exists for that day, it skips the copy

---

## 📂 Folder Structure Example

destinyfolder/
├── 2026-01-20/
│ └── fodlerprueba/
├── 2026-01-21/
│ └── fodlerprueba/

yaml
Copy code

---

## 🧩 Requirements

- Python 3.8+
- Required libraries:
  ```bash
  pip install schedule
(Standard libraries used: os, shutil, datetime, time)

🛠 Configuration
Edit the following paths in the script:

python
Copy code
source_dir = r"C:\Users\Fernando Agamez\Desktop\fodlerprueba"
destination_dir = r"C:\Users\Fernando Agamez\Desktop\destinyfolder"
Set the execution time (24h format):

python
Copy code
schedule.every().day.at("18:57").do(...)
▶️ How to Run
bash
Copy code
python backup.py
Output:

arduino
Copy code
service running... Press Ctrl+C to stop.
The script will keep running and execute the backup at the scheduled time.
