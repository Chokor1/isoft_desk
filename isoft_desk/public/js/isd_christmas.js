// Christmas mode: snow, a winter village and lights on the desk shell between the
// two dates in Isoft Desk Settings. This only adds and removes the layers;
// isd_christmas.css draws and moves them, so nothing runs on a timer here.
(function () {
	const conf = (frappe.boot && frappe.boot.isoft_desk) || {};
	if (!conf.active || !conf.christmas) return;

	const root = document.documentElement;
	const layers = [];

	function add(html, place) {
		const el = $(html).get(0);
		place($(el));
		layers.push(el);
	}

	function sync() {
		const on = window.isd_core.in_season(conf.christmas, frappe.datetime.get_today());
		if (on === !!layers.length) return;
		if (!on) {
			layers.splice(0).forEach((el) => el.remove());
			root.removeAttribute("data-isd-christmas");
			return;
		}
		root.setAttribute("data-isd-christmas", "desk");
		add('<div class="isd-snow" aria-hidden="true"><i></i><i></i><i></i></div>', ($el) => $el.prependTo(".isd-sidebar"));
		// takes only the height the module list leaves free (flex), so it never sits behind a label
		add('<div class="isd-village" aria-hidden="true"></div>', ($el) => $el.insertBefore(".isd-sidebar .isd-foot"));
		add('<div class="isd-lights" aria-hidden="true"><i></i><i></i></div>', ($el) => $el.appendTo($(".navbar").first()));
	}

	// isd_shell.js draws the sidebar on the same event, registered before this one
	$(document).on("app_ready", sync);
	// a desk left open overnight starts or ends the season at the next page change
	$(document).on("page-change", () => {
		if (window.isd_shell && window.isd_shell.$side) sync();
	});
})();
