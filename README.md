# 🌿 GreenStep: AI-Powered Carbon Impact Tracker

**GreenStep** is a Django-based Environmental, Social, and Governance (ESG) platform designed to help developers and managers track, analyze, and offset their operational carbon footprint. Using Gemini AI, it turns complex utility bills into actionable environmental data.

## 🚀 Key Features

* **AI Bill Auditing:** Upload images of electricity or cloud infrastructure bills, and Gemini AI automatically extracts consumption units.
* **Dynamic Dashboard:** Real-time visualization of CO2 impact using **Chart.js**.
* **Tree Offset Calculation:** Automatically calculates how many trees are required to offset your specific carbon load (1 tree ≈ 21kg CO2/year).
* **Manager Oversight:** A dedicated view for organization-wide impact and PDF report generation.
* **Personalized AI Tips:** Get custom suggestions on how to reduce your specific emission sources.

## 🛠️ Tech Stack

* **Backend:** Django (Python)
* **Database:** SQLite (Development) / PostgreSQL (Production)
* **Frontend:** Tailwind CSS, Font Awesome
* **Data Viz:** Chart.js
* **AI Integration:** Google Gemini Pro Vision

## 📂 Project Structure

Green_Step-main/
├── core/                  # Main App: Models, Views, and Templates
│   ├── migrations/        # Database migration files
│   ├── static/core/       # CSS, JS, and local images
│   ├── templates/core/    # HTML files (dashboard.html, base.html)
│   ├── models.py          # Data blueprints (Profile, CarbonEntry, etc.)
│   └── views.py           # Logic for dashboards and AI processing
├── green_step/            # Project Configuration
│   ├── settings.py        # Middleware, Static Config, and API Keys
│   └── urls.py            # Main routing for the website
├── media/                 # Uploaded Bill Images (for AI analysis)
├── venv/                  # Python Virtual Environment
├── .env                   # Environment variables (Secret Keys)
├── db.sqlite3             # Local Database
├── manage.py              # Django command-line utility
├── requirements.txt       # List of Python dependencies
└── README.md              # Project documentation