// The report print dialog's "With Letter head" box starts as Print Settings says.
(function () {
	const orig = frappe.ui && frappe.ui.get_print_settings;
	if (!orig) return;
	frappe.ui.get_print_settings = function (...args) {
		const settings = (locals[":Print Settings"] || {})["Print Settings"] || {};
		// read before the call: core writes the user's answers back into settings
		const with_letterhead = settings.with_letterhead;
		const dialog = orig.apply(this, args);
		if (with_letterhead && dialog && dialog.set_value) dialog.set_value("with_letter_head", 1);
		return dialog;
	};
	// wrappers of this function in other apps mark it so they wrap only once
	Object.assign(frappe.ui.get_print_settings, orig);
})();
