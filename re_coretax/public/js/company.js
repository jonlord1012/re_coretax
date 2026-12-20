//// Copyright (c) 2026, Binjava Makmur Technology and contributors
//// For license information, please see license.txt

frappe.ui.form.on("Company", {
	use_company_nitku: function (frm) {
		frm.set_value(
			"companys_nitku",
			frm.doc.use_company_nitku ? "" : "000000",
		);
	},

	onload: function (frm) {
		frm.add_custom_button(
			__("Create Re CoreTaxTemplate"),
			function () {
				frappe.call({
					method: "re_coretax.utils.template_tax.create_re_coretax_template",
					args: {
						company: frm.doc.name,
					},
					callback: function (response) {
						if (response.message) {
							frappe.msgprint(
								__(
									"Sales Taxes and Charges Template created successfully.",
								),
								__("Success"),
							);
						} else {
							frappe.msgprint({
								message: __(
									"Sales Taxes and Charges Template already exists.",
								),
								indicator: "red",
								title: __("Failed"),
							});
						}
					},
				});
			},
			__("Manage"),
		);
	},
});
