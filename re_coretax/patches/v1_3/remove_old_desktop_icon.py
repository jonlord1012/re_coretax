import frappe


def execute():
    for icon_name in ("Indonesia CoreTax", "Indonesia Localization"):
        if frappe.db.exists("Desktop Icon", icon_name):
            frappe.delete_doc("Desktop Icon", icon_name, force=True)
