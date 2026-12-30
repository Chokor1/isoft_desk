// Print page (page_js hook, runs right after core's print.js): no PDF button.
(function () {
	const proto = frappe.ui.form.PrintView && frappe.ui.form.PrintView.prototype;
	if (!proto || proto.isd_no_pdf) return;
	proto.isd_no_pdf = true;
	const setup_toolbar = proto.setup_toolbar;
	proto.setup_toolbar = function (...args) {
		const page = this.page;
		const add_button = page.add_button;
		page.add_button = function (label, ...rest) {
			return label === __("PDF") ? $() : add_button.call(this, label, ...rest);
		};
		try {
			return setup_toolbar.apply(this, args);
		} finally {
			page.add_button = add_button;
		}
	};
})();
