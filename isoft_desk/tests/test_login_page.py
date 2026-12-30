import unittest

import frappe
from frappe.utils import set_request
from frappe.website.render import build_page


class TestLoginPage(unittest.TestCase):
	def render(self):
		# the page as a visitor gets it: route, context (www/login.py) and template
		frappe.set_user("Guest")
		try:
			set_request(method="GET", path="login")
			frappe.local.path = None
			return build_page("login")
		finally:
			frappe.set_user("Administrator")

	def test_vault_is_drawn_once_around_cores_form(self):
		page = self.render()
		self.assertEqual(page.count('class="isoft-login-root"'), 1)
		self.assertEqual(page.count('class="isoft-vault"'), 1)
		for part in ('id="login_email"', 'id="login_password"', "form-forgot", "isoft_login_logo.png"):
			self.assertIn(part, page)

	def test_doors_open_only_after_cores_own_handlers_exist(self):
		script = self.render()
		self.assertLess(script.index("login.login_handlers = "), script.index("core_success"))


class TestVersion(unittest.TestCase):
	def test_sidebar_shows_the_release_number(self):
		from isoft_desk import boot

		original = boot.get_settings
		boot.get_settings = lambda: {"enabled": 1, "rollout": "Everyone", "pilot_users": [], "pilot_roles": []}
		try:
			frappe.set_user("Administrator")
			bootinfo = frappe._dict(page_info={})
			boot.boot_session(bootinfo)
		finally:
			boot.get_settings = original
		self.assertEqual(bootinfo.isoft_desk["version"], getattr(frappe, "ISOFT_VERSION", ""))
