app_name = "re_coretax"
app_title = "RE CoreTax"
app_publisher = "Binjava Makmur Technology"
app_description = "Localization of ERPNext for Indonesia region, including Indonesia Tax and Charges feature"
app_email = "info@binjava.id"
app_license = "agpl-3.0"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "re_coretax",
# 		"logo": "/assets/re_coretax/logo.png",
# 		"title": "RE CoreTax",
# 		"route": "/re_coretax",
# 		"has_permission": "re_coretax.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/re_coretax/css/re_coretax.css"
# app_include_js = "/assets/re_coretax/js/re_coretax.js"

# include js, css files in header of web template
# web_include_css = "/assets/re_coretax/css/re_coretax.css"
# web_include_js = "/assets/re_coretax/js/re_coretax.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "re_coretax/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

doctype_js = {
    "Sales Invoice": "public/js/sales_invoice.js",
    "Customer Group": "public/js/customer_group.js",
    "Customer": "public/js/customer.js",
    "Item": "public/js/item.js",
    "Company": "public/js/company.js",
}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "re_coretax/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "re_coretax.utils.jinja_methods",
# 	"filters": "re_coretax.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "re_coretax.install.before_install"
# after_install = "re_coretax.install.after_install"
after_install = "re_coretax.utils.install.init_setup_eil"

# Uninstallation
# ------------

# before_uninstall = "re_coretax.uninstall.before_uninstall"
# after_uninstall = "re_coretax.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "re_coretax.utils.before_app_install"
# after_app_install = "re_coretax.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "re_coretax.utils.before_app_uninstall"
# after_app_uninstall = "re_coretax.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "re_coretax.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

doc_events = {
    "Sales Invoice": {
        "before_cancel": [
            "re_coretax.re_coretax.doc_events.sales_invoice.set_tin_status_before_cancel_si",
            "re_coretax.re_coretax.doc_events.sales_invoice.set_si_had_tin_before",
        ],
        "before_save": "re_coretax.re_coretax.doc_events.sales_invoice.calculate_other_tax_base_amount_and_total",
        "validate": "re_coretax.re_coretax.doc_events.sales_invoice.set_sales_taxes_template_values",
    }
}

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"re_coretax.tasks.all"
# 	],
# 	"daily": [
# 		"re_coretax.tasks.daily"
# 	],
# 	"hourly": [
# 		"re_coretax.tasks.hourly"
# 	],
# 	"weekly": [
# 		"re_coretax.tasks.weekly"
# 	],
# 	"monthly": [
# 		"re_coretax.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "re_coretax.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "re_coretax.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "re_coretax.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["re_coretax.utils.before_request"]
# after_request = ["re_coretax.utils.after_request"]

# Job Events
# ----------
# before_job = ["re_coretax.utils.before_job"]
# after_job = ["re_coretax.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"re_coretax.auth.validate"
# ]

fixtures = [
    {
        "dt": "Custom Field",
        "filters": [
            [
                "name",
                "in",
                [
                    "Customer Group-customer_tax_code",
                    "Customer Group-kode_pajak",
                    "Customer-company_address_tax_id",
                    "Customer-company_name_tax_id",
                    "Customer-customer_pkp",
                    "Customer-custom_nik",
                    "Customer-custom_country",
                    "Customer-custom_tax_country_code",
                    "Customer-custom_coretax",
                    "Customer-custom_customer_id_type",
                    "Customer-custom_passport_number",
                    "Customer-custom_customer_email_as_per_tax_id",
                    "Customer-custom_customers_nitku",
                    "Customer-custom_column_break_cd8gi",
                    "Sales Invoice-custom_tax_invoice_number",
                    "Sales Invoice-custom_nomor_faktur_pajak",
                    "Sales Invoice-custom_tanggal_faktur_pajak",
                    "Sales Invoice-custom_coretax_status",
                    "Sales Invoice-custom_transaction_code",
                    "Sales Invoice-custom_column_break_acrkf",
                    "Sales Invoice-custom_is_xml_generated",
                    "Sales Invoice-custom_coretax_xml_exporter",
                    "Sales Invoice-custom_total_luxury_goods_tax",
                    "Sales Invoice-custom_total_other_tax_base",
                    "Sales Invoice-custom_si_had_tin_before",
                    "Sales Invoice-tax_additional_description",
                    "Sales Invoice-tax_additional_reference",
                    "Sales Invoice-linking_sales_invoice_to_tax_invoice_number",
                    "Sales Invoice-custom_coretax",
                    "Sales Invoice-custom_customer_pkp",
                    "Sales Invoice-custom_transaction_code",
                    "Sales Invoice-custom_tax_invoice_type",
                    "Sales Invoice-custom_tax_additional_info",
                    "Sales Invoice-custom_tax_facility_stamp",
                    "Sales Invoice-custom_tax_custom_document",
                    "Country-custom_coretax",
                    "Country-custom_coretax_countryref",
                    "Branch-custom_branchs_nitku",
                    "Item-custom_coretax",
                    "Item-custom_barang_jasa_opt",
                    "Item-custom_barang_jasa_ref",
                    "Item-custom_unit_ref",
                    "Sales Taxes and Charges Template-custom_transaction_code",
                    "Sales Invoice Item-custom_coretax",
                    "Sales Invoice Item-custom_vat_amount",
                    "Sales Invoice Item-custom_other_tax_base_amount",
                    "Sales Invoice Item-custom_luxury_goods_tax_rate",
                    "Sales Invoice Item-custom_luxury_goods_tax_amount",
                    "Sales Invoice Item-custom_unit_ref",
                    "Sales Invoice Item-custom_kode_barang_jasa_ref",
                    "UOM-custom_coretax",
                    "UOM-custom_coretax_unit_ref",
                    "Purchase Invoice-custom_invoice_received_date",
                    "Purchase Invoice-custom_tanggal_faktur_pajak",
                    "Purchase Invoice-custom_no_bukti_potong",
                    "Purchase Invoice-custom_nomor_faktur_pajak",
                    "Purchase Invoice-custom_kode_objek_pajak",
                    "Sales Taxes and Charges-custom_column_break_kla2o",
                    "Sales Taxes and Charges-custom_use_temporary_rate",
                    "Sales Taxes and Charges-custom_temporary_rate",
                    "Sales Taxes and Charges Template-custom_tax_facility_stamp",
                    "Sales Taxes and Charges Template-custom_tax_additional_info",
                    "Sales Taxes and Charges Template-custom_coretax",
                    "Sales Taxes and Charges-custom_temporary_rate_float",
                    "Company-custom_use_company_nitku",
                    "Company-custom_companys_nitku",
                    "Sales Invoice-custom_coretax_tab",
                    "Sales Invoice-custom_tax_custom_document_period",
                    "Sales Invoice Item-custom_column_break_tuznn",
                    "Sales Invoice Item-custom_kode_barang_jasa_opt",
                ],
            ]
        ],
    },
    {
        "dt": "Property Setter",
        "filters": [
            [
                "name",
                "in",
                [
                    "Sales Invoice-tax_id-fetch_from",
                    "Sales Invoice-main-field_order",
                    "Country-main-field_order",
                    "Branch-branch-unique",
                    "Branch-main-field_order",
                    "Item-main-field_order",
                    "UOM-main-field_order",
                    "Customer-main-field_order",
                    "Customer-tax_id-default",
                    "Sales Taxes and Charges Template-main-field_order",
                    "Sales Invoice Item-main-field_order",
                    "Company-main-field_order",
                ],
            ]
        ],
    },
    {"dt": "Role", "filters": [["name", "in", ["Pajak Admin", "Pajak User"]]]},
    {"dt": "Re CoreTax Settings"},
]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }
