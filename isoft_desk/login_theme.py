"""Login page theme: light or dark from the last desk session in this browser.

The desk saves the user's theme in localStorage["isoft_theme"] on every load and
theme switch (public/js/isd_theme_memory.js). The login page knows no user, so
an inline script in <head> reads that value before the first paint (no flash)
and falls back to the operating system preference. isd_login.css styles the
light variant from the data-isd-login attribute it sets.
"""
import json

from isoft_desk.activation import get_settings

EARLY_SCRIPT = """<script>(function () {
	var theme = null;
	try { theme = localStorage.getItem("isoft_theme"); } catch (e) {}
	if (theme !== "light" && theme !== "dark") {
		theme = window.matchMedia && window.matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark";
	}
	document.documentElement.setAttribute("data-isd-login", theme);
})();</script>"""


# Christmas mode: marks <html> before the first paint when today is in the season,
# then adds the layers isd_christmas.css draws. Each vault door carries its half of
# the village, so the doors take it with them when they open.
CHRISTMAS_SCRIPT = """<script>(function (season) {
	var now = new Date(), pad = function (n) { return (n < 10 ? "0" : "") + n; };
	var today = now.getFullYear() + "-" + pad(now.getMonth() + 1) + "-" + pad(now.getDate());
	if (season.from.length === 5) {
		// MM-DD: every year, as isd_core.in_season
		var day = today.slice(5);
		if (season.from <= season.to ? day < season.from || day > season.to : day < season.from && day > season.to) return;
	} else if (today < season.from || today > season.to) return;
	document.documentElement.setAttribute("data-isd-christmas", "login");
	document.addEventListener("DOMContentLoaded", function () {
		var vault = document.querySelector(".isoft-vault");
		if (!vault) return;
		vault.insertAdjacentHTML("beforeend", '<div class="isd-xmas-air"><div class="isd-snow"><i></i><i></i><i></i></div><div class="isd-lights"><i></i><i></i></div></div>');
		vault.querySelectorAll(".vault-door").forEach(function (door) {
			door.insertAdjacentHTML("afterbegin", '<div class="isd-xmas-village"></div>');
		});
	});
})(%s);</script>"""


def update_website_context(context):
	# match the template, not the URL: logout goes to "/", which renders the
	# login page when it is the website home page
	if context.get("template") != "www/login.html":
		return None
	settings = get_settings()
	if not settings.get("enabled"):
		return None
	head_html = (context.get("head_html") or "") + EARLY_SCRIPT
	if settings.get("christmas"):
		head_html += CHRISTMAS_SCRIPT % json.dumps(settings["christmas"])
	return {"head_html": head_html}
