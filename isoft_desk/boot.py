import frappe
from frappe.desk.desktop import get_desk_sidebar_items

from isoft_desk.activation import get_settings, is_active_for
from isoft_desk.counts import workspaces_with_counts
from isoft_desk.navigation import HIDDEN_ROUTES, RAIL_ROUTES, build_groups


def boot_session(bootinfo):
	# runs on every desk boot for every user: a failure here must never stop the
	# desk from loading, it only falls back to the standard desk
	try:
		_boot_session(bootinfo)
	except Exception:
		frappe.log_error(frappe.get_traceback(), "ISOFT Desk boot failed")
		bootinfo.isoft_desk = {"active": False}


def _boot_session(bootinfo):
	user = frappe.session.user
	settings = get_settings()
	if not is_active_for(user, frappe.get_roles(user), settings):
		bootinfo.isoft_desk = {"active": False}
		return

	bootinfo.isoft_desk = {
		"active": True,
		# the release number the Command Center reads too
		"version": getattr(frappe, "ISOFT_VERSION", None) or "",
		"groups": build_groups(get_desk_sidebar_items()),
		"rail_routes": RAIL_ROUTES,
		"hidden_routes": HIDDEN_ROUTES,
		"count_workspaces": workspaces_with_counts(),
		"christmas": settings.get("christmas"),
	}
