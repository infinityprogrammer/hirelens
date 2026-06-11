# HireLens — Implementation Progress

## Phase 1 — DocTypes ✅
- [x] `Job Opening` DocType (JSON + controller)
  - Fields: job_title, company, location, job_type, department, description, requirements, status, opens_on, closes_on, posted_by
  - Permissions: Guest=Read, System Manager=All
- [x] `Job Applicant` DocType (JSON + controller)
  - Fields: applicant_name, email_id, phone_number, job_opening, years_of_experience, linkedin_profile, cover_letter, resume, status, application_date
  - Permissions: Guest=Create, System Manager=All
- [x] `bench migrate` run successfully

## Phase 2 — Backend API ✅
- [x] `hirelens/hirelens/hirelens/api.py`
  - `get_job_openings()` — public, lists Open jobs
  - `get_job_opening(name)` — public, single job detail
  - `submit_application(**kwargs)` — public, creates Job Applicant
  - `get_dashboard_summary()` — auth required, jobs with applicant counts
  - `get_applications(job_opening)` — auth required, list applicants
  - `update_application_status(name, status)` — auth required

## Phase 3 — Frontend ✅
- [x] `components/JobCard.vue` — job card with type badge, location, deadline
- [x] `components/ApplicantRow.vue` — applicant row with status selector
- [x] `pages/JobList.vue` — public job board with search
- [x] `pages/JobDetail.vue` — full job detail with apply CTA
- [x] `pages/Apply.vue` — application form with file upload
- [x] `pages/Dashboard.vue` — employer dashboard (auth-guarded)
- [x] `router.js` updated with 4 routes + auth guard

## Phase 4 — Hooks ✅
- [x] `add_to_apps_screen` configured in `hooks.py`

## Upcoming / Future Enhancements
- [ ] Email notification to applicant on submission
- [ ] Email notification to HR when new application arrives
- [ ] Job Opening list view in Desk with applicant count column
- [ ] Custom role "Hiring Manager" with scoped permissions
- [ ] Pagination for large applicant lists
- [ ] Filter jobs by type/location on the public board
