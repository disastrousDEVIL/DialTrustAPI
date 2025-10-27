
# 📞 Global Phone Directory Backend (DRF Assignment)

This Django REST Framework project implements a **secure, scalable global phone directory system**.  
It allows users to register, manage contacts, report spam, search across the global directory, and view insights through a clean, data-driven **User Interaction Dashboard**.

---

## 🚀 Setup Instructions

### 1. Clone and Install
```bash
git clone <your-fork-url>
cd hiring-challenge
pip install -r app/requirements.txt
```
### 2. Run Migrations
```bash
python app/manage.py migrate
```
### 3. Start the Server
```bash
python app/manage.py runserver
```
### 4. (Optional) Populate Sample Data
```bash
python app/seed_interaction.py
```
## Now visit:

API Root: http://127.0.0.1:8000/api/

Dashboard: http://127.0.0.1:8000/dashboard/

Admin Panel: http://127.0.0.1:8000/admin/

## 🔐 Authentication
All APIs require JWT authentication.

Register
```bash
POST /api/user/signup
Body:

json
{
  "first_name": "Krish",
  "phone_number": "9000000001",
  "password": "test123"
} 
```
Login
```bash 
pgsql
POST /api/user/login
Include the token in your requests:
Authorization: Bearer <access_token>
```

## 📚 API Endpoints
/api/user/signup	
POST	Register a new user

/api/user/login	
POST	Log in (or auto-register if phone not found)

/api/user/register_or_login	
POST	Combined register/login endpoint

/api/contact	
POST	Add new contact for logged-in user

/api/spam	
POST	Report a phone number as spam

/api/search?q=<query>
GET	Search directory by name or phone

/api/search/detail/<uuid>	
GET	Fetch detailed record info

/api/interaction	
POST	Log a user interaction (call, message, spam_report)

/api/interaction/recent	
GET	Recent interactions for a user

/api/interaction/top	
GET	Top contacts (most frequent)

/api/interaction/spam-stats	
GET	Spam report statistics

/dashboard/	
GET	Visual dashboard with analytics

## 🧩 Data Models
### 🧍 User
id (UUID)
first_name, last_name
phone_number (unique)
email (optional)
password (hashed via Django)

### 📇 Contact
first_name, last_name
phone_number
created_by, updated_by

### 🚨 ScamRecord
phone_number
description
reported_by
Prevents duplicate spam reports per user per number

### 🔄 UserInteraction
initiator: user who started the interaction
receiver: user who received the interaction
interaction_type: call | message | spam_report
metadata: extra info (e.g., call duration)
created_at, updated_at

All interaction tables are indexed for efficient aggregations and analytics.

## 📊 Dashboard Overview
URL: /dashboard/
Displays live interaction insights using Bootstrap + Chart.js:

Top Contacts (Bar Chart): most frequent communication partners

Spam Reports (Pie Chart): spam distribution per user

Recent Interactions (Table): latest 10 activities

All data updates automatically when new interactions are logged via the API.

### 🧠 Design Highlights
JWT Authentication – Secure access control for all endpoints

Phone Normalization – Consistent phone formatting with/without country codes

Fuzzy Search – Matches by name and exact phone

Pagination & Ranking – Efficient global search results

Indexed Models – Optimized for large datasets

Atomic Transactions – Prevents partial writes on failures

Chart.js Visualization – Clean and dynamic frontend dashboard

## 🧪 Example Requests
### ➕ Create Contact
```bash
POST /api/contact
Authorization: Bearer <token>
json
{
  "first_name": "Lisa",
  "last_name": "Mathews",
  "phone_number": "9876543210"
}
```

### ⚠️ Report Spam
```bash
POST /api/spam
Authorization: Bearer <token>
json
{
  "phone_number": "9876543210",
  "description": "Scam call from unknown number"
}
```
### 🔍 Search Directory
```bash
sql
GET /api/search?q=lisa
Authorization: Bearer <token>
```
### 🧰 Technologies Used
Python 3.11
Django 5.0
Django REST Framework
SimpleJWT (Token Auth)
PostgreSQL
Bootstrap 5
Chart.js

### 🧑‍💻 Developer
Krish Batra
Eternel Web Dev Studio | VybeCode
🔗 vybecode.in

### 📝 License
This repository is for educational and assessment purposes only.
All code written adheres to DRF best practices for modularity, readability, and scalability.
