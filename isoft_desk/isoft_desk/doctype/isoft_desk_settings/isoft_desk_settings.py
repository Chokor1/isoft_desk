import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import getdate

from isoft_desk.activation import clear_settings_cache


class IsoftDeskSettings(Document):
	def validate(self):
		if not self.christmas_enabled:
			return
		if not (self.christmas_from and self.christmas_to):
			frappe.throw(_("Christmas Mode needs a From Date and a To Date"))
		if getdate(self.christmas_from) > getdate(self.christmas_to):
			frappe.throw(_("Christmas Mode: To Date cannot be before From Date"))

	def on_update(self):
		clear_settings_cache()
