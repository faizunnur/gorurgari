# GorurGari Build Notes

## Project
- Name: gorurgari-test
- Cloud: AWS EC2 t3.small, us-east-1
- VCS: GitHub
- Stack: Python 3.11 / Django 4.2 / PostgreSQL / Nginx / Gunicorn

## Status
- [x] Meta approved
- [x] Architecture written (rev 1)
- [x] Pipeline written (rev 1)
- [x] Design approved
- [x] Plan approved
- [x] Scaffold generated (python/django)
- [x] store app created (models, views, urls, admin, context_processors, tests)
- [x] Netflix-dark templates written (base, home, product_list, product_detail, cart, checkout, order_list, order_detail, register, login, search)
- [x] Terraform IaC written (infra/main.tf, variables.tf, outputs.tf)
- [x] Ansible playbook written (ansible/site.yml)
- [x] README, .env.example, pytest.ini written
- [ ] validate_project
- [ ] create_repo_and_push
- [ ] set_pipeline_secret (DB_PASSWORD, APP_SECRET_KEY)
- [ ] deploy

## Key Decisions
- Django project module name: gorurgari_test (from scaffold)
- PostgreSQL local on EC2 (Tier 1 - no RDS)
- Nginx on port 80, Gunicorn on 127.0.0.1:8000
- Session-based cart for guests, user-linked for authenticated users
- Ansible uses community.general for postgresql_user/postgresql_db

## Pitfalls to watch
- Pipeline test stage uses sqlite (DATABASE_URL=sqlite:///test.db) to avoid needing Postgres in CI
- community.general collection must be installed in configure stage before ansible-playbook
- configure stage re-runs terraform init to get instance IP (self-sufficient job rule)
- Python 3.11 available in Ubuntu 22.04 apt repos natively
