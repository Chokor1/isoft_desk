import frappe


def execute():
	"""Christmas Mode is on by default: sites that never saved the setting get it on,
	with no dates (1 to 31 December every year). A site that switched it off keeps it off."""
	frappe.reload_doc("isoft_desk", "doctype", "isoft_desk_settings")
	saved = frappe.db.sql(
		"select 1 from tabSingles where doctype='Isoft Desk Settings' and field='christmas_enabled'"
	)
	if not saved:
		frappe.db.set_value("Isoft Desk Settings", None, "christmas_enabled", 1)
	frappe.cache().delete_value("isoft_desk_settings")
