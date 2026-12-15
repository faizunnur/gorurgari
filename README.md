# 🛒 GorurGari — Premium E-Commerce Platform

A Netflix-inspired dark-themed e-commerce website built with Django, PostgreSQL, and deployed on AWS EC2.

---

## 🚀 Features

- 🎨 **Netflix-style dark UI** — horizontal product rows, hover effects, red/black palette
- 🛍️ **Product Catalog** — categories, search, filters, featured & new arrivals
- 🛒 **Shopping Cart** — add/remove/update items, session-based for guests
- 🧾 **Checkout & Orders** — full order flow with status tracking
- 👤 **User Auth** — register, login, profile, order history
- ⚙️ **Admin Panel** — manage products, categories, orders via Django admin
- 🐘 **PostgreSQL** database
- 🔧 **Nginx** reverse proxy on port 80
- 🏗️ **Terraform** IaC on AWS EC2 (t3.small, us-east-1)
- 🤖 **GitHub Actions** CI/CD pipeline

---

## 🛠️ Local Development

### Prerequisites
- Python 3.11+
- PostgreSQL (or use SQLite for dev)

### Setup
```bash
git clone https://github.com/YOUR_USERNAME/gorurgari.git
cd gorurgari
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your local settings
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://localhost:8000 in your browser.

### Add Sample Data
Go to http://localhost:8000/admin/ and add:
1. **Categories** (e.g. Electronics, Clothing, Books)
2. **Products** with prices, images, and stock

---

## 🌐 Deployment

Deployed automatically via GitHub Actions on push to `main`.

### Pipeline stages:
1. **Lint** — flake8 code quality check
2. **Test** — Django unit tests
3. **Provision** — Terraform creates EC2 instance + EIP + security groups
4. **Configure** — Ansible installs PostgreSQL, Nginx, Gunicorn, deploys app
5. **Verify** — health check confirms the site is live

### Required GitHub Secrets:
| Secret | Description |
|--------|-------------|
| `DB_PASSWORD` | PostgreSQL password (auto-set) |
| `APP_SECRET_KEY` | Django secret key (auto-set) |

---

## 🏗️ Architecture

```
User → Nginx (port 80) → Gunicorn (port 8000) → Django App → PostgreSQL
```

- **EC2 t3.small** — Ubuntu 22.04, us-east-1
- **Elastic IP** — stable public IP
- **PostgreSQL** — local on the EC2 instance
- **Nginx** — reverse proxy + static files
- **Gunicorn** — WSGI server (3 workers)
- **systemd** — process management

---

## 📁 Project Structure

```
gorurgari/
├── store/              # E-commerce Django app
│   ├── models.py       # Category, Product, Cart, Order models
│   ├── views.py        # All views
│   ├── urls.py         # URL routing
│   └── admin.py        # Admin configuration
├── templates/          # HTML templates (Netflix dark UI)
├── gorurgari_test/     # Django project settings
├── infra/              # Terraform IaC
├── ansible/            # Ansible configuration playbook
└── requirements.txt
```

---

## 🔐 Secrets Rotation

To rotate the DB password:
1. Update `DB_PASSWORD` secret in GitHub repository settings
2. Update the password in PostgreSQL: `ALTER USER gorurgari PASSWORD 'newpass';`
3. Re-run the deployment pipeline

---

*Built with ❤️ by GorurGari Team*
