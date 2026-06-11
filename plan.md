# HireLens Recruitment Platform — Implementation Plan

## Context

The app is a clean Frappe v16 skeleton (one module "HireLens", no DocTypes, no API, one stub Vue page). The goal is to build a full recruitment workflow: organisations post Job Openings on a public board → candidates apply as Job Applicants → organisations review and action applications through a private dashboard. Backend is Frappe, frontend is the existing Vue 3 / frappe-ui SPA.

---

## Phase 1 — DocTypes ✅

Create two DocTypes as JSON + Python controller files under `hirelens/hirelens/hirelens/doctype/`.

> **Note:** Frappe requires DocType files at `<module>/doctype/<doctype_name>/`, not directly under `<module>/`.

### Job Opening (`hirelens/hirelens/hirelens/doctype/job_opening/`)
| Field | Type | Notes |
|---|---|---|
| job_title | Data | required, title field |
| company | Data | required |
| location | Data | |
| job_type | Select | Full-time / Part-time / Contract / Internship |
| department | Data | |
| description | Text Editor | rich text |
| requirements | Text Editor | |
| status | Select | Draft / Open / Closed — default Draft |
| opens_on | Date | |
| closes_on | Date | |
| posted_by | Link → User | set to `frappe.session.user` on insert |

Permissions: **Guest** = Read. **System Manager** = all.

### Job Applicant (`hirelens/hirelens/hirelens/doctype/job_applicant/`)
| Field | Type | Notes |
|---|---|---|
| applicant_name | Data | required, title field |
| email_id | Data | required |
| phone_number | Data | |
| job_opening | Link → Job Opening | required |
| years_of_experience | Float | |
| linkedin_profile | Data | |
| cover_letter | Long Text | |
| resume | Attach | |
| status | Select | Applied / Under Review / Shortlisted / Rejected / Hired — default Applied |
| application_date | Date | default today, read only |

Permissions: **Guest** = Create only. **System Manager** = all.

Run `bench --site site1.localhost migrate` after adding both DocTypes.

---

## Phase 2 — Backend API ✅

File: `hirelens/hirelens/hirelens/api.py`

Called from frontend as `frappe.call('hirelens.hirelens.api.<method>')`.

| Method | Auth | Description |
|---|---|---|
| `get_job_openings()` | Guest | Returns list of Open job openings |
| `get_job_opening(name)` | Guest | Returns single opening detail |
| `submit_application(**kwargs)` | Guest | Inserts Job Applicant, validates duplicate, returns new name |
| `get_dashboard_summary()` | Required | Returns jobs with applicant counts |
| `get_applications(job_opening)` | Required | Returns applicants filtered by job |
| `update_application_status(name, status)` | Required | Updates applicant status |

---

## Phase 3 — Frontend Pages & Router ✅

Base path: `/frontend` (set in `router.js` and proxied via `vite.config.js`).

| File | Route | Visibility |
|---|---|---|
| `pages/JobList.vue` | `/` | Public — job board with search |
| `pages/JobDetail.vue` | `/jobs/:id` | Public — full description + apply CTA |
| `pages/Apply.vue` | `/jobs/:id/apply` | Public — form with FileUploader for resume |
| `pages/Dashboard.vue` | `/dashboard` | Auth-guarded — employer applicant review |
| `components/JobCard.vue` | — | Reusable job card |
| `components/ApplicantRow.vue` | — | Applicant row with inline status selector |

### Router auth guard
If `meta.requiresAuth` and `window.frappe?.session?.user === 'Guest'` → redirect to `/login?redirect-to=/frontend/dashboard`.

### Key frappe-ui patterns used
- `createResource` with `auto: true` for data fetching
- `call` for mutations (`submit_application`, `update_application_status`)
- `FileUploader` for resume upload in Apply.vue
- `Badge`, `LoadingIndicator`, `FeatherIcon` from frappe-ui

---

## Phase 4 — hooks.py ✅

```python
add_to_apps_screen = [
    {"name": "hirelens", "title": "HireLens", "route": "/frontend"}
]
```

---

## Phase 5 — Seed Data ✅

Seed function at `hirelens/hirelens/hirelens/seeds.py` → `seed_jobs()`.

Run with: `bench --site site1.localhost execute hirelens.hirelens.seeds.seed_jobs`

6 jobs across TechNova Inc., GrowthPilot, DataStream, and Craftly.

---

## Verification

1. `bench --site site1.localhost migrate` — no errors
2. `http://site1.localhost:8080/` — job board with 6 listings
3. Click a job → detail page with description and Apply button
4. Submit application with resume → success screen, record in Desk
5. `http://site1.localhost:8080/dashboard` as Guest → redirects to login
6. Login as Administrator/123 → dashboard shows jobs with applicant counts
7. Change applicant status in dashboard → updates live

---

## Lessons Learned

- Frappe DocType JSON files must live at `<module>/doctype/<doctype_name>/`, not directly under `<module>/`.
- `bench execute` only accepts a single Python expression — use a module function (`module.path.func`) for multi-statement scripts.
- The bench Python env (`./env/bin/python`) requires running from the bench root with proper `frappe.init()` before connecting.
