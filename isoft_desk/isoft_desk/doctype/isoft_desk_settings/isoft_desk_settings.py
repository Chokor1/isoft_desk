import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import getdate

from isoft_desk.activation import clear_settings_cache


class IsoftDeskSettings(Document):
	def validate(self):
		if not self.christmas_enabled or not (self.christmas_from or self.christmas_to):
			return  # every year, 1 to 31 December
		if not (self.christmas_from and self.christmas_to):
			frappe.throw(_("Christmas Mode: set both dates, or leave both empty for 1 to 31 December every year"))
		if getdate(self.christmas_from) > getdate(self.christmas_to):
			frappe.throw(_("Christmas Mode: To Date cannot be before From Date"))

	def on_update(self):
		clear_settings_cache()
