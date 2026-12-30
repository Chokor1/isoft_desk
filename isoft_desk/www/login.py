"""Core's login page context, with the ISOFT name and logo on the card."""
from frappe.www.login import get_context as core_get_context

no_cache = True


def get_context(context):
	context = core_get_context(context) or context
	context["logo"] = "/assets/isoft_desk/images/isoft_login_logo.png"
	context["app_name"] = "ISOFT ERP"
	return context
