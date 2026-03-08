# Pharma Assist

Pharma Assist is a Python-based desktop application built with Tkinter and MySQL for managing a pharmacy. 

**Created by Krish Patel and Vishwas Patel**

## Screenshots
<p align="center">
  <img src="photos/1.png" width="45%" />
  <img src="photos/2.png" width="45%" />
</p>
<p align="center">
  <img src="photos/3.png" width="45%" />
  <img src="photos/4.png" width="45%" />
</p>
<p align="center">
  <img src="photos/5.png" width="45%" />
  <img src="photos/6.png" width="45%" />
</p>

## Features
- **Billing**: Create bills for patients, update medicine stock automatically, and save generated bills into a local CSV and the database.
- **Stock Update**: Add new medicines, update existing stock details, and keep track of medicinal supplies, expiry dates, and MRPs.
- **Agent Details**: Register new agents (suppliers), update their profiles, manage their pending bills, and track agent records.
- **Sales History**: Track and search previous patient bills by bill number, purchase date, or patient name.

## Requirements
- Python 3.x
- MySQL Server

## Setup Instructions

### 1. Database Setup
1. Ensure your local MySQL server is running.
2. The default credentials expected by the application are:
   - **Host:** localhost
   - **User:** root
   - **Password:** 12345678
   - **Database:** pharmacy
   
   *(If your MySQL credentials are different, you will need to update the `mc.connect` calls in `BILLING.py`, `STOCKUPDATE.py`, `agent.py`, and `history.py`)*

3. Open your MySQL client or terminal and run the provided SQL script to create the database and tables:
   ```bash
   mysql -u root -p < database_setup.sql
   ```

### 2. Environment Setup
Create and activate a virtual environment, then install the dependencies:
```bash
# Optional but recommended: create a virtual environment
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# venv\Scripts\activate   # On Windows

# Install required packages
pip install -r requirements.txt
```

### 3. Running the Application
To start the application, run the `login.py` script:
```bash
python3 login.py
```
**Login Credentials**:
- **Username:** `pharma`
- **Password:** `12345`

After successfully logging in, you will be directed to the Options Dashboard where you can access Billing, Stock Update, Agent Details, and Sales History.

### 4. Demo Data (Optional)
If you'd like to populate the database with sample data to test the application or take screenshots, you can run the included `demo_data.sql` script:
```bash
mysql -u root -p < demo_data.sql
```
