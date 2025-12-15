# Django CRM — MVP

Simple MVP CRM system built with Django.

## Tech Stack
- Python 3.13
- Django 6.0
- SQLite 

---

## Features Implemented

### Core Models
- **Client**
  - name, phone, email, created_at
- **Deal**
  - client, title, amount, status (new / in_progress / won / lost), created_at
- **Note**
  - deal, text, created_at

### CRUD Interface
- Full CRUD for Clients, Deals, and Notes
- Custom UI pages (not admin-only)
- Django Admin enabled for quick management

### Client Features
- Client list with:
  - pagination
  - search by name, phone, or email
- Client detail page:
  - displays all related deals
- Create deal directly for a selected client

### Deal Features
- Deal list with optional filtering by status
- Deal detail page:
  - deal information
  - list of notes
  - inline form to add a new note

### API
- `GET /api/clients/`
- `GET /api/deals/?status=new`


### Tests
- Client search test
- API filter by deal status test
- Add note on deal detail test

**Run tests:**
```bash
python manage.py test crm
```

---

## How to Run the Project

### 1. Clone repository
```bash
git clone https://github.com/max-pp/DjangoProject.git
cd DjangoProject
```

### 2. Create virtual environment
```bash
python -m venv .venv

# Linux/Mac
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```
### 3. Install dependencies
```bash
pip install -r requirements.txt
```
### 4. Apply migrations
```bash
python manage.py migrate
```
### 5. Create superuser (optional)
```bash
python manage.py createsuperuser
```
### 6. Run development server
```bash
python manage.py runserver
```
Open in browser:

  -  **Main app:** http://127.0.0.1:8000/

  -  **Admin panel:** http://127.0.0.1:8000/admin/ 


## Chosen Approach

Django with Class-Based Views and custom templates
This approach allows fast MVP development while keeping code clean, readable, and extensible.

