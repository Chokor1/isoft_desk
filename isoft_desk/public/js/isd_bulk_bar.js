// The bar that floats at the bottom while list rows are selected, holding core's own
// bulk actions. Moved here from Frappe core's list_view.js on 2026-12-30; a core that
// still has it keeps its own. Loads before isd_list.js, which makes room for it.
(function () {
	const conf = (frappe.boot && frappe.boot.isoft_desk) || {};
	const proto = frappe.views && frappe.views.ListView && frappe.views.ListView.prototype;
	if (!conf.active || !proto || proto.update_bulk_bar) return;

	const on_row_checked = proto.on_row_checked;
	proto.on_row_checked = function (...args) {
		const out = on_row_checked.apply(this, args);
		this.update_bulk_bar();
		return out;
	};

	// the bar holds the standard actions, so core's Actions menu would repeat them. It
	// stays for DocTypes with a workflow (their transitions live there) and in the Report
	// view, whose rows are ticked in its grid and never open the bar
	const toggle_actions_menu_button = proto.toggle_actions_menu_button;
	proto.toggle_actions_menu_button = function (toggle) {
		const has_workflow = (this.workflow_action_menu_items || []).length > 0;
		toggle_actions_menu_button.call(this, toggle);
		if (toggle && !has_workflow && this.view_name !== "Report") this.page.hide_actions_menu();
	};

	proto.setup_bulk_bar = function () {
		if (this.$bulk_bar) return;
		this.$bulk_bar = $(`
			<div class="list-bulk-bar" style="display:none;">
				<span class="bulk-count"></span>
				<div class="bulk-actions"></div>
				<button class="bulk-clear" title="${__("Clear selection")}">
					${frappe.utils.icon("close", "sm")}
				</button>
			</div>
		`).appendTo(this.page.wrapper);

		this.$bulk_bar.find(".bulk-clear").on("click", () => {
			this.$result.find(".list-row-checkbox:checked").prop("checked", false);
			this.$result.find(".list-check-all").prop("checked", false);
			this.on_row_checked();
		});
	};

	proto.update_bulk_bar = function () {
		this.setup_bulk_bar();
		const count = this.$checks ? this.$checks.length : 0;
		if (!count) {
			this.$bulk_bar.hide();
			return;
		}
		this.$bulk_bar.find(".bulk-count").text(__("{0} selected", [count]));

		// the buttons are built once, from core's bulk actions
		const $actions = this.$bulk_bar.find(".bulk-actions");
		if (!$actions.data("built")) {
			(this.actions_menu_items || [])
				.filter(item => !item.condition || item.condition())
				.forEach(item => {
					$('<button class="btn btn-sm bulk-action-btn"></button>')
						.toggleClass("bulk-danger", /delete/i.test(item.label))
						.text(item.label)
						.on("click", () => item.action())
						.appendTo($actions);
				});
			$actions.data("built", true);
		}
		this.$bulk_bar.css("display", "flex");
	};
})();
