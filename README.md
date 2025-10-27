# 📞 DialTrust API

## Empowering trust in every call  
A secure and scalable backend built with **Django REST Framework**, designed to power a global phone directory.  
DialTrust lets users register, manage contacts, report spam numbers, search globally, and view real-time analytics through a visual dashboard.

---

## 🚀 Quick Start

### 1️⃣ Clone & Install
```bash
git clone https://github.com/disastrousDEVIL/DialTrustAPI.git
cd DialTrustAPI
pip install -r app/requirements.txt
````

### 2️⃣ Run Database Migrations

```bash
python app/manage.py migrate
```

### 3️⃣ Start the Development Server

```bash
python app/manage.py runserver
```

### 4️⃣ (Optional) Seed Sample Data

```bash
python app/seed_interaction.py
```

---

## 🌐 Access Points

* **API Root:** [http://127.0.0.1:8000/api/](http://127.0.0.1:8000/api/)
* **Dashboard:** [http://127.0.0.1:8000/dashboard/](http://127.0.0.1:8000/dashboard/)
* **Admin Panel:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## 🔐 Authentication

All APIs are secured with **JWT (JSON Web Token)** authentication.

### ➕ Register

```bash
POST /api/user/signup
{
  "first_name": "Krish",
  "phone_number": "9000000001",
  "password": "test123"
}
```

### 🔑 Login

```bash
POST /api/user/login
```

Include your token in subsequent requests:

```
Authorization: Bearer <access_token>
```

---

## 📚 API Endpoints

| Endpoint                      | Method | Description                      |
| ----------------------------- | ------ | -------------------------------- |
| `/api/user/signup`            | POST   | Register a new user              |
| `/api/user/login`             | POST   | Log in or auto-register          |
| `/api/user/register_or_login` | POST   | Combined register/login endpoint |
| `/api/contact`                | POST   | Add a new contact                |
| `/api/spam`                   | POST   | Report a phone number as spam    |
| `/api/search?q=<query>`       | GET    | Search global directory          |
| `/api/search/detail/<uuid>`   | GET    | Fetch detailed record info       |
| `/api/interaction`            | POST   | Log a user interaction           |
| `/api/interaction/recent`     | GET    | Get recent interactions          |
| `/api/interaction/top`        | GET    | Fetch top contacts               |
| `/api/interaction/spam-stats` | GET    | Spam statistics                  |
| `/dashboard/`                 | GET    | Visual analytics dashboard       |

---

## 🧩 Data Models

### 🧍 User

* **id** (UUID)
* first_name, last_name
* phone_number *(unique)*
* email *(optional)*
* password *(hashed)*

### 📇 Contact

* first_name, last_name
* phone_number
* created_by, updated_by

### 🚨 ScamRecord

* phone_number
* description
* reported_by
* Prevents duplicate reports per user

### 🔄 UserInteraction

* initiator *(user who started the interaction)*
* receiver *(user who received it)*
* interaction_type *(call | message | spam_report)*
* metadata *(e.g., call duration)*
* created_at, updated_at

All models are **indexed** for high-performance analytics and aggregations.

---

## 📊 Dashboard Overview

URL: `/dashboard/`

Built using **Bootstrap 5** and **Chart.js**, the dashboard provides live insights:

* 📈 **Top Contacts:** Most frequent communication partners
* ⚠️ **Spam Reports:** Spam distribution per user
* 🕒 **Recent Interactions:** Latest 10 logged activities

All data updates dynamically when new interactions are logged via the API.
---
### 📸 Dashboard Preview
![User Interaction Dashboard](dashboard.png)
---

## 🧠 Key Design Highlights

✅ **JWT Authentication** — Secure access control
✅ **Phone Normalization** — Consistent format with/without country codes
✅ **Fuzzy Search** — Matches by partial name or full number
✅ **Pagination & Ranking** — Optimized for scalability
✅ **Atomic Transactions** — Prevents partial DB writes
✅ **Indexed Models** — Fast lookups for large datasets
✅ **Chart.js Visualization** — Interactive analytics

---

## 🧪 Example Requests

### ➕ Create Contact

```bash
POST /api/contact
Authorization: Bearer <token>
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
{
  "phone_number": "9876543210",
  "description": "Scam call from unknown number"
}
```

### 🔍 Search Directory

```bash
GET /api/search?q=lisa
Authorization: Bearer <token>
```

---

## 🧰 Tech Stack

* **Language:** Python 3.11
* **Framework:** Django 5.0 + Django REST Framework
* **Auth:** SimpleJWT
* **Database:** PostgreSQL
* **Frontend (Dashboard):** Bootstrap 5, Chart.js

---

## 🧑‍💻 Developer

**Krish Batra**
🌐 [vybecode.in](https://vybecode.in)
📧 [krishbatra3@gmail.com](krishbatra3@gmail.com)
---

## 📝 License

This repository is for **educational and assessment purposes** only.
All code follows DRF best practices for **modularity, readability, and scalability**.
