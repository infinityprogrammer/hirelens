import frappe
from frappe.model.document import Document


class JobOpening(Document):
	def before_insert(self):
		self.posted_by = frappe.session.user
