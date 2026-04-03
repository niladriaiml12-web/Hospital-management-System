# 🏥 Hospital Management System (HMS)

A full-featured **Hospital Management System** built with **Django 6**, designed to streamline hospital operations — from patient registration and doctor scheduling to prescriptions and billing — all behind a clean, modern dark-themed UI.

---

## 📋 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Data Models](#-data-models)
- [Getting Started](#-getting-started)
- [Configuration](#-configuration)
- [URL Routes](#-url-routes)
- [User Roles](#-user-roles)
- [Screenshots](#-screenshots)
- [License](#-license)

---

## ✨ Features

| Module | Capabilities |
|---|---|
| **Authentication** | Role-based login (Admin, Doctor, Patient, Staff), custom user model |
| **Patients** | Registration, profiles, medical history, blood group tracking |
| **Doctors** | Profiles, specialities, availability scheduling, consultation fees |
| **Appointments** | Book, confirm, cancel, complete — with conflict prevention |
| **Prescriptions** | Medicine lists with dosage/frequency, follow-up scheduling |
| **Billing** | Invoice generation, tax calculation, payment status tracking |
| **Dashboard** | Stats overview for all modules in one place |
| **REST API** | DRF-powered API endpoints with session authentication |

---

## 🛠 Tech Stack

| Layer | Technology |
|---|---|
| **Backend Framework** | Django 6.0 |
| **API** | Django REST Framework 3.14+ |
| **Database** | MySQL (production) / SQLite (development fallback) |
| **Frontend** | Bootstrap 5, Vanilla CSS, Bootstrap Icons |
| **Forms** | django-crispy-forms + crispy-bootstrap5 |
| **Image Handling** | Pillow |
| **Language** | Python 3.x |

---

## 📁 Project Structure

```
H_M_S/
│
├── H_M_S/                  # Core Django project config
│   ├── settings.py          # All project settings
│   ├── urls.py              # Root URL dispatcher
│   ├── wsgi.py
│   └── asgi.py
│
├── accounts/               # Custom user model & authentication
├── patients/               # Patient profiles & medical history
├── doctors/                # Doctor profiles & availability
├── appointments/           # Appointment booking & management
├── prescriptions/          # Digital prescriptions & medicines
├── billing/                # Invoicing & payment tracking
│
├── templates/              # HTML templates (per-app subdirectories)
│   ├── base.html            # Shared layout with sidebar & topbar
│   ├── accounts/
│   ├── dashboard/
│   ├── patients/
│   ├── doctors/
│   ├── appointments/
│   ├── prescriptions/
│   └── billing/
│
├── static/
│   └── css/
│       └── hms.css          # Custom dark-navy themed stylesheet
│
├── manage.py
├── requirements.txt
└── README.md
```

---

## 🗃 Data Models

### `accounts.CustomUser`
Extends Django's `AbstractUser` with:
- `user_type` — `PATIENT`, `DOCTOR`, `ADMIN`, or `STAFF`
- `phone` — contact number
- `is_verified` — account verification flag

### `patients.Patient`
- Linked 1-to-1 with `CustomUser`
- Stores: name, DOB, gender, blood group, address, emergency contact, photo
- Auto-calculates age
- Related to `MedicalHistory` records

### `doctors.Doctor`
- Linked 1-to-1 with `CustomUser`
- Specialities: General, Cardiology, Neurology, Orthopedics, Pediatrics, Gynecology, Dermatology, ENT, Ophthalmology, Psychiatry
- Stores: consultation fee, available days/time slots, bio, experience

### `appointments.Appointment`
- Links `Patient` ↔ `Doctor`
- Statuses: `PENDING` → `CONFIRMED` → `COMPLETED` / `CANCELLED`
- Unique constraint on `(doctor, date, time)` to prevent double-booking

### `prescriptions.Prescription`
- Linked to `Appointment`, `Patient`, and `Doctor`
- `medicines` stored as JSON: `[{"name": "...", "dosage": "...", "frequency": "..."}]`
- Supports follow-up date and collection status

### `billing.Bill`
- Links to `Patient` and optionally an `Appointment`
- Bill types: Consultation, Medicine, Diagnostic Tests, Other
- Auto-calculates `total_amount = amount + tax_amount`
- Payment statuses: `PAID`, `PENDING`, `PARTIAL`

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- MySQL Server (or use SQLite for development)
- pip

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd H_M_S
```

### 2. Create & Activate Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux / macOS
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

> **MySQL support:** also run `pip install mysqlclient`

### 4. Configure the Database

Edit `H_M_S/settings.py` and update the `DATABASES` section:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'hms',
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

Create the MySQL database:

```sql
CREATE DATABASE hms CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 5. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create a Superuser

```bash
python manage.py createsuperuser
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

Visit: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
Admin panel: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## ⚙️ Configuration

Key settings in `H_M_S/settings.py`:

| Setting | Value | Purpose |
|---|---|---|
| `AUTH_USER_MODEL` | `accounts.CustomUser` | Custom user model |
| `LOGIN_URL` | `/login/` | Redirect for unauthenticated users |
| `LOGIN_REDIRECT_URL` | `/dashboard/` | Post-login destination |
| `LOGOUT_REDIRECT_URL` | `/` | Post-logout destination |
| `CRISPY_TEMPLATE_PACK` | `bootstrap5` | Form styling |
| `STATIC_URL` | `/static/` | Static files URL |
| `MEDIA_URL` | `/media/` | Uploaded files URL |

---

## 🔗 URL Routes

| URL Pattern | App | Description |
|---|---|---|
| `/` | accounts | Landing / login page |
| `/dashboard/` | accounts | Main dashboard |
| `/login/`, `/logout/` | accounts | Authentication |
| `/patients/` | patients | Patient list & management |
| `/doctors/` | doctors | Doctor list & management |
| `/appointments/` | appointments | Appointment management |
| `/prescriptions/` | prescriptions | Prescription management |
| `/billing/` | billing | Billing & invoices |
| `/admin/` | Django Admin | Admin panel |

---

## 👥 User Roles

| Role | Access Level |
|---|---|
| **Admin** | Full access to all modules and Django admin |
| **Doctor** | View/manage own appointments, write prescriptions |
| **Patient** | View own appointments, prescriptions, bills |
| **Staff** | Manage registrations, billing, scheduling |

---

## 🎨 UI Design

The HMS uses a **dark navy sidebar** design with:
- CSS custom properties (design tokens) for consistent theming
- Responsive layout with collapsible sidebar
- Bootstrap 5 components styled with a custom `hms.css`
- Gradient branding (`#00c6ff` → `#0072ff`)
- Color-coded status badges for appointments and billing

---

## 📦 requirements.txt

```
django>=5.2
djangorestframework>=3.14
pillow>=10.0
django-crispy-forms>=2.0
crispy-bootstrap5>=0.7
mysqlclient        # Add this for MySQL support
```

---

## 🔒 Security Notes

> ⚠️ Before deploying to production:

1. Change `SECRET_KEY` to a strong, random value
2. Set `DEBUG = False`
3. Restrict `ALLOWED_HOSTS` to your actual domain
4. Use environment variables for sensitive settings (DB passwords, secret keys)
5. Switch to PostgreSQL or a managed MySQL instance
6. Configure proper SSL/HTTPS

---

## 📄 License

This project is licensed under the **MIT License**.

```
MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

<p align="center">Built with ❤️ using Django</p>
