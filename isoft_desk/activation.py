"""Who sees the new desk: a site switch, on for every user by default; a pilot
list of users and roles is kept only for trying a change on a few people first."""
import frappe

SETTINGS_CACHE_KEY = "isoft_desk_settings"


def is_active_for(user, roles, settings):
	if user == "Guest" or not settings.get("enabled"):
		return False
	if settings.get("rollout") == "Everyone":
		return True
	if user in settings.get("pilot_users", []):
		return True
	return bool(set(roles) & set(settings.get("pilot_roles", [])))


def get_settings():
	cached = frappe.cache().get_value(SETTINGS_CACHE_KEY)
	if cached:
		return cached
	doc = frappe.get_cached_doc("Isoft Desk Settings")
	settings = {
		"enabled": doc.enabled,
		"rollout": doc.rollout or "Everyone",
		"pilot_users": [row.user for row in doc.pilot_users],
		"pilot_roles": [row.role for row in doc.pilot_roles],
		"christmas": _christmas_dates(doc),
	}
	frappe.cache().set_value(SETTINGS_CACHE_KEY, settings)
	return settings


# the season when no dates are set: month-day, so it comes back every year
DEFAULT_CHRISTMAS = {"from": "12-01", "to": "12-31"}


def _christmas_dates(doc):
	"""The season's first and last day as text, or None when the mode is off:
	YYYY-MM-DD for a season set by date, MM-DD for the yearly default.

	Only the dates travel: the browser decides whether today is inside them, so
	a boot payload cached before the season still starts and ends on the day.
	doc.get: a site updated but not migrated yet has no such fields."""
	if not doc.get("christmas_enabled"):
		return None
	if not (doc.get("christmas_from") and doc.get("christmas_to")):
		return dict(DEFAULT_CHRISTMAS)
	return {"from": str(doc.get("christmas_from")), "to": str(doc.get("christmas_to"))}


def clear_settings_cache():
	frappe.cache().delete_value(SETTINGS_CACHE_KEY)
	# boot payloads are cached per user; drop them so the next reload re-decides
	frappe.cache().delete_key("bootinfo")
