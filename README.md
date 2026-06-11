# HireLens

**Hiring Smarter** — An open recruitment platform built on [Frappe](https://frappeframework.com) v16.

Organisations post job openings on a public board. Candidates browse, read the full description, and apply directly — no account required. Hiring teams review applications and manage statuses through a private dashboard.

---

## Screenshots

### Job Board
![HireLens job board showing 6 open positions in a two-column grid](specs/screenshot.png)

### Job Detail
![Job detail page for Senior Frontend Engineer at TechNova Inc.](specs/screenshot-detail.png)

---

## Features

- **Public job board** — searchable grid of open positions with type, location, department, and deadline
- **Job detail page** — full description, requirements, and one-click apply
- **Application form** — name, email, phone, experience, LinkedIn, cover letter, and resume (PDF/DOC) upload
- **Employer dashboard** — review all applicants per job, filter by status, update status inline
- **Frappe Desk integration** — Job Openings and Job Applicants are first-class DocTypes manageable from Desk

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | [Frappe](https://frappeframework.com) v16 (Python) |
| Frontend | Vue 3 + [frappe-ui](https://github.com/frappe/frappe-ui) + Tailwind CSS |
| Build | Vite 2 |
| Database | MariaDB (via Frappe) |

---

## Installation

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app https://github.com/your-org/hirelens --branch main
bench --site your-site install-app hirelens
bench --site your-site migrate
```

To seed demo data:

```bash
bench --site your-site execute hirelens.hirelens.seeds.seed_jobs
```

---

## Development

**Requirements:** [bench](https://github.com/frappe/bench), Node 18+, Yarn

```bash
# Start the Frappe backend
bench start

# Start the Vite dev server (in a second terminal, from apps/hirelens/frontend/)
yarn dev
```

Open `http://site1.localhost:8080/frontend/` in your browser.

**Build for production:**

```bash
cd frontend && yarn build
bench --site your-site migrate   # picks up the built assets
```

**Run tests:**

```bash
bench --site your-site run-tests --app hirelens
```

**Lint (pre-commit):**

```bash
cd apps/hirelens
pre-commit install       # once
pre-commit run --all-files
```

---

## Project Structure

```
hirelens/
├── hirelens/                   # Python package
│   ├── hooks.py                # App registration, routing rules
│   ├── hirelens/               # HireLens module
│   │   ├── doctype/
│   │   │   ├── job_opening/    # Job Opening DocType (JSON + controller)
│   │   │   └── job_applicant/  # Job Applicant DocType (JSON + controller)
│   │   ├── api.py              # Whitelisted API methods
│   │   └── seeds.py            # Demo data seeder
├── frontend/
│   └── src/
│       ├── pages/
│       │   ├── JobList.vue     # Public job board
│       │   ├── JobDetail.vue   # Job detail + apply CTA
│       │   ├── Apply.vue       # Application form
│       │   └── Dashboard.vue   # Employer dashboard (auth-guarded)
│       └── components/
│           ├── JobCard.vue
│           └── ApplicantRow.vue
├── plan.md                     # Implementation plan
└── specs/
    └── progress.md             # Feature progress tracker
```

---

## API Reference

All methods live under `hirelens.hirelens.api` and are called via `frappe.call`.

| Method | Auth | Description |
|---|---|---|
| `get_job_openings()` | Public | List all Open job postings |
| `get_job_opening(name)` | Public | Single job detail |
| `submit_application(**kwargs)` | Public | Submit a new application |
| `get_dashboard_summary()` | Login required | Jobs with applicant counts |
| `get_applications(job_opening)` | Login required | Applicants for a job |
| `update_application_status(name, status)` | Login required | Update applicant status |

---

## License

MIT
