import frappe
from frappe.model.document import Document


class JobApplicant(Document):
	def before_insert(self):
		self.application_date = frappe.utils.today()
		self.status = "Applied"
