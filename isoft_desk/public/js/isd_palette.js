// Ctrl+K quick launcher: jump to any doctype, report, page or workspace. Results
// come from core's own search, so they match the search box. Moved here from
// Frappe core on 2026-12-30; a core that still has it keeps its own.
(function () {
	const conf = (frappe.boot && frappe.boot.isoft_desk) || {};
	if (!conf.active || frappe.ui.CommandPalette) return;

	frappe.ui.CommandPalette = class CommandPalette {
		constructor() {
			this.is_open = false;
			this.active_index = 0;
			this.flat = [];
			this.make();
			this.bind_events();
		}

		make() {
			this.$backdrop = $(`
				<div class="command-palette-backdrop" style="display:none;">
					<div class="command-palette" role="dialog" aria-label="${__("Command palette")}">
						<div class="cp-input-wrap">
							<span class="cp-search-icon">${frappe.utils.icon("search", "md")}</span>
							<input
								type="text"
								class="cp-input"
								placeholder="${__("Search or jump to…")}"
								autocomplete="off"
								spellcheck="false"
							>
							<kbd class="cp-esc">esc</kbd>
						</div>
						<div class="cp-results"></div>
						<div class="cp-footer">
							<span><kbd>↑</kbd><kbd>↓</kbd> ${__("navigate")}</span>
							<span><kbd>↵</kbd> ${__("open")}</span>
							<span><kbd>esc</kbd> ${__("close")}</span>
						</div>
					</div>
				</div>
			`).appendTo(document.body);

			this.$input = this.$backdrop.find(".cp-input");
			this.$results = this.$backdrop.find(".cp-results");
		}

		bind_events() {
			$(document).on("keydown.command_palette", e => {
				if ((e.metaKey || e.ctrlKey) && (e.key === "k" || e.key === "K")) {
					e.preventDefault();
					e.stopPropagation();
					this.toggle();
				}
			});

			// click on the dimmed backdrop closes
			this.$backdrop.on("mousedown", e => {
				if (e.target === this.$backdrop[0]) this.close();
			});

			this.$input.on(
				"input",
				frappe.utils.debounce(() => this.refresh(), 120)
			);

			this.$input.on("keydown", e => {
				if (e.key === "ArrowDown") {
					e.preventDefault();
					this.move(1);
				} else if (e.key === "ArrowUp") {
					e.preventDefault();
					this.move(-1);
				} else if (e.key === "Enter") {
					e.preventDefault();
					this.select(this.active_index);
				} else if (e.key === "Escape") {
					e.preventDefault();
					this.close();
				}
			});

			this.$results.on("click", ".cp-item", e => {
				this.select($(e.currentTarget).data("index"));
			});
			this.$results.on("mousemove", ".cp-item", e => {
				const idx = $(e.currentTarget).data("index");
				if (idx !== this.active_index) this.set_active(idx);
			});
		}

		toggle() {
			this.is_open ? this.close() : this.open();
		}

		open() {
			this.is_open = true;
			this.$backdrop.css("display", "flex");
			document.body.classList.add("cp-open");
			this.$input.val("");
			this.refresh();
			setTimeout(() => this.$input.trigger("focus"), 0);
		}

		close() {
			this.is_open = false;
			this.$backdrop.hide();
			document.body.classList.remove("cp-open");
		}

		refresh() {
			const txt = (this.$input.val() || "").trim();
			let groups = [];
			try {
				groups = frappe.search.utils.get_nav_results(txt) || [];
			} catch (e) {
				groups = [];
			}
			groups = groups.filter(g => g.results && g.results.length);
			this.render(groups);
		}

		render(groups) {
			this.$results.empty();
			this.flat = [];
			let idx = 0;

			if (!groups.length) {
				this.$results.append(`<div class="cp-empty">${__("No results")}</div>`);
				return;
			}

			groups.forEach(group => {
				const $group = $(`<div class="cp-group"></div>`);
				$(`<div class="cp-group-title">${group.title}</div>`).appendTo($group);
				group.results.slice(0, 8).forEach(item => {
					const label = item.label || item.value || "";
					const type = item.type
						? `<span class="cp-item-type">${__(item.type)}</span>`
						: "";
					$(`
						<div class="cp-item" data-index="${idx}">
							<span class="cp-item-label">${label}</span>
							${type}
						</div>
					`).appendTo($group);
					this.flat.push(item);
					idx++;
				});
				$group.appendTo(this.$results);
			});

			this.set_active(0);
		}

		set_active(idx) {
			this.active_index = idx;
			const $items = this.$results.find(".cp-item");
			$items.removeClass("active");
			const $active = $items.filter(`[data-index="${idx}"]`).addClass("active");
			if ($active.length) $active[0].scrollIntoView({ block: "nearest" });
		}

		move(delta) {
			if (!this.flat.length) return;
			let idx = this.active_index + delta;
			if (idx < 0) idx = this.flat.length - 1;
			if (idx >= this.flat.length) idx = 0;
			this.set_active(idx);
		}

		select(idx) {
			const item = this.flat[idx];
			if (!item) return;
			this.close();
			if (item.route_options) {
				frappe.route_options = item.route_options;
			}
			if (item.onclick) {
				item.onclick(item.match);
			} else if (item.route) {
				frappe.set_route(item.route);
			}
		}
	};

	$(() => {
		if (!frappe.ui.command_palette) {
			frappe.ui.command_palette = new frappe.ui.CommandPalette();
		}
	});

	// core gives Ctrl+K to the list sidebar; that moves to Ctrl+B
	function free_ctrl_k(proto, method) {
		const orig = proto && proto[method];
		if (!orig) return;
		proto[method] = function (...args) {
			const items = orig.apply(this, args);
			(items || []).forEach(item => {
				if (item.shortcut === "Ctrl+K") item.shortcut = "Ctrl+B";
			});
			return items;
		};
	}
	free_ctrl_k(frappe.views.ListView && frappe.views.ListView.prototype, "get_menu_items");
	free_ctrl_k(frappe.views.ReportView && frappe.views.ReportView.prototype, "report_menu_items");
})();
