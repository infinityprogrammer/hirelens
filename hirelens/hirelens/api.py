import frappe
from frappe import _


@frappe.whitelist(allow_guest=True)
def get_job_openings():
	jobs = frappe.get_all(
		"Job Opening",
		filters={"status": "Open"},
		fields=["name", "job_title", "company", "location", "job_type", "department", "closes_on", "opens_on"],
		order_by="creation desc",
	)
	return jobs


@frappe.whitelist(allow_guest=True)
def get_job_opening(name):
	if not frappe.db.exists("Job Opening", name):
		frappe.throw(_("Job Opening not found"), frappe.DoesNotExistError)

	job = frappe.get_doc("Job Opening", name)

	if job.status != "Open":
		frappe.throw(_("This job opening is no longer active"), frappe.PermissionError)

	return job.as_dict()


@frappe.whitelist(allow_guest=True)
def submit_application(
	job_opening,
	applicant_name,
	email_id,
	phone_number=None,
	years_of_experience=None,
	linkedin_profile=None,
	cover_letter=None,
	resume=None,
):
	if not frappe.db.exists("Job Opening", job_opening):
		frappe.throw(_("Invalid Job Opening"))

	if frappe.db.exists("Job Applicant", {"email_id": email_id, "job_opening": job_opening}):
		frappe.throw(_("You have already applied for this position"))

	doc = frappe.get_doc(
		{
			"doctype": "Job Applicant",
			"job_opening": job_opening,
			"applicant_name": applicant_name,
			"email_id": email_id,
			"phone_number": phone_number,
			"years_of_experience": years_of_experience,
			"linkedin_profile": linkedin_profile,
			"cover_letter": cover_letter,
			"resume": resume,
		}
	)
	doc.insert(ignore_permissions=True)
	frappe.db.commit()

	return {"name": doc.name, "message": _("Application submitted successfully")}


@frappe.whitelist()
def get_dashboard_summary():
	if frappe.session.user == "Guest":
		frappe.throw(_("Authentication required"), frappe.AuthenticationError)

	jobs = frappe.get_all(
		"Job Opening",
		filters={"status": ["in", ["Open", "Closed"]]},
		fields=["name", "job_title", "company", "location", "job_type", "status", "closes_on"],
		order_by="creation desc",
	)

	for job in jobs:
		job["applicant_count"] = frappe.db.count("Job Applicant", {"job_opening": job["name"]})

	return jobs


@frappe.whitelist()
def get_applications(job_opening=None):
	if frappe.session.user == "Guest":
		frappe.throw(_("Authentication required"), frappe.AuthenticationError)

	filters = {}
	if job_opening:
		filters["job_opening"] = job_opening

	applicants = frappe.get_all(
		"Job Applicant",
		filters=filters,
		fields=[
			"name",
			"applicant_name",
			"email_id",
			"phone_number",
			"job_opening",
			"years_of_experience",
			"linkedin_profile",
			"status",
			"application_date",
			"resume",
			"cover_letter",
		],
		order_by="creation desc",
	)
	return applicants


@frappe.whitelist()
def update_application_status(name, status):
	if frappe.session.user == "Guest":
		frappe.throw(_("Authentication required"), frappe.AuthenticationError)

	valid_statuses = ["Applied", "Under Review", "Shortlisted", "Rejected", "Hired"]
	if status not in valid_statuses:
		frappe.throw(_("Invalid status"))

	if not frappe.db.exists("Job Applicant", name):
		frappe.throw(_("Application not found"), frappe.DoesNotExistError)

	frappe.db.set_value("Job Applicant", name, "status", status)
	frappe.db.commit()

	return {"message": _("Status updated")}
