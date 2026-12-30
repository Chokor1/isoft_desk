from . import __version__ as app_version

app_name = "isoft_desk"
app_title = "ISOFT Desk"
app_publisher = "ISOFT LDA"
app_description = "New desk shell and module pages for ISOFT ERP"
app_icon = "octicon octicon-file-directory"
app_color = "grey"
app_email = "ai.accounts@isoft.co.ao"
app_license = "MIT"

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/isoft_desk/css/isoft_desk.css"
# app_include_js = "/assets/isoft_desk/js/isoft_desk.js"

# include js, css files in header of web template
# web_include_css = "/assets/isoft_desk/css/isoft_desk.css"
# web_include_js = "/assets/isoft_desk/js/isoft_desk.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "isoft_desk/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
#	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Installation
# ------------

# before_install = "isoft_desk.install.before_install"
# after_install = "isoft_desk.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "isoft_desk.uninstall.before_uninstall"
# after_uninstall = "isoft_desk.uninstall.after_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "isoft_desk.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
#	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
#	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
#	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
#	"*": {
#		"on_update": "method",
#		"on_cancel": "method",
#		"on_trash": "method"
#	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
#	"all": [
#		"isoft_desk.tasks.all"
#	],
#	"daily": [
#		"isoft_desk.tasks.daily"
#	],
#	"hourly": [
#		"isoft_desk.tasks.hourly"
#	],
#	"weekly": [
#		"isoft_desk.tasks.weekly"
#	]
#	"monthly": [
#		"isoft_desk.tasks.monthly"
#	]
# }

# Testing
# -------

# before_tests = "isoft_desk.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
#	"frappe.desk.doctype.event.event.get_events": "isoft_desk.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
#	"Task": "isoft_desk.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Request Events
# ----------------
# before_request = ["isoft_desk.utils.before_request"]
# after_request = ["isoft_desk.utils.after_request"]

# Job Events
# ----------
# before_job = ["isoft_desk.utils.before_job"]
# after_job = ["isoft_desk.utils.after_job"]

# User Data Protection
# --------------------

user_data_fields = [
	{
		"doctype": "{doctype_1}",
		"filter_by": "{filter_by}",
		"redact_fields": ["{field_1}", "{field_2}"],
		"partial": 1,
	},
	{
		"doctype": "{doctype_2}",
		"filter_by": "{filter_by}",
		"partial": 1,
	},
	{
		"doctype": "{doctype_3}",
		"strict": False,
	},
	{
		"doctype": "{doctype_4}"
	}
]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
#	"isoft_desk.auth.validate"
# ]


# Ships `frappe.boot.isoft_desk`; inactive users get only {"active": false}.
boot_session = "isoft_desk.boot.boot_session"

# Plain files, no bundling. isd_core.js must load before isd_shell.js.
app_include_js = [
	"/assets/isoft_desk/js/isd_core.js",
	"/assets/isoft_desk/js/isd_theme_memory.js",
	"/assets/isoft_desk/js/isd_icons.js",
	"/assets/isoft_desk/js/isd_print.js",
	"/assets/isoft_desk/js/isd_shell.js",
	"/assets/isoft_desk/js/isd_workspace.js",
	"/assets/isoft_desk/js/isd_palette.js",
	"/assets/isoft_desk/js/isd_bulk_bar.js",
	"/assets/isoft_desk/js/isd_list.js",
	"/assets/isoft_desk/js/isd_form.js",
	"/assets/isoft_desk/js/isd_report.js",
	"/assets/isoft_desk/js/isd_christmas.js",
]
app_include_css = [
	# first: it stands in for rules that used to be part of core's own CSS
	"/assets/isoft_desk/css/isd_base.css",
	"/assets/isoft_desk/css/isd_palette.css",
	"/assets/isoft_desk/css/isd_tokens.css",
	"/assets/isoft_desk/css/isd_shell.css",
	"/assets/isoft_desk/css/isd_workspace.css",
	"/assets/isoft_desk/css/isd_menus.css",
	"/assets/isoft_desk/css/isd_list.css",
	"/assets/isoft_desk/css/isd_form.css",
	"/assets/isoft_desk/css/isd_report.css",
	"/assets/isoft_desk/css/isd_views.css",
	# the loading screen is styled for every user: it paints before boot
	"/assets/isoft_desk/css/isd_loader.css",
	"/assets/isoft_desk/css/isd_christmas.css",
]

# Core's print page without its PDF button.
page_js = {"print": "public/js/isd_print_page.js"}

# Login page (www/login.html): light or dark from the last desk session in this browser.
update_website_context = ["isoft_desk.login_theme.update_website_context"]
web_include_css = [
	"/assets/isoft_desk/css/isd_login.css",
	"/assets/isoft_desk/css/isd_christmas.css",
]
