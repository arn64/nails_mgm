# Part of Nails MGM. See LICENSE file for full copyright and licensing details.

{
    "name": "Salón de Belleza (Uñas y Cejas)",
    "version": "19.0.1.9.1",
    "summary": "Gestión de arreglos de uñas y cejas: servicios, citas, clientas y técnicas",
    "description": """
Salón de Belleza - Uñas y Cejas
===============================
Gestión sencilla para salones de uñas y cejas:

* Catálogo de servicios de uñas y cejas (precio y duración).
* Citas con clienta, servicios, técnica, fecha y estado.
* Ficha de clienta con alergias, preferencias e historial.
* Técnicas/empleadas con comisión estimada sobre servicios realizados.
* Control de solapamientos de citas confirmadas.
* Días de trabajo configurables para la reserva web (por defecto, de lunes a viernes).
* Creación opcional de presupuesto/pedido de venta desde una cita confirmada o realizada.
* Precios acordados al confirmar, cobros parciales, devoluciones e informes de ingresos.
    """,
    "author": "Nails MGM",
    "category": "Services/Beauty",
    "depends": ["base", "mail", "sale_management", "website"],
    "data": [
        # Security and access control
        "security/beauty_security.xml",
        "security/ir.model.access.csv",
        # Data files for initial setup and configuration
        "data/beauty_sequence.xml",
        "data/beauty_weekday_data.xml",
        "data/beauty_service_data.xml",
        "data/beauty_appointment_mail.xml",
        "data/beauty_config_data.xml",
        "data/beauty_cron.xml",
        # Views and UI
        "views/beauty_service_views.xml",
        "views/beauty_technician_views.xml",
        "views/beauty_appointment_views.xml",
        "views/beauty_appointment_payment_views.xml",
        "views/res_partner_views.xml",
        "views/beauty_booking_templates.xml",
        # Wizards
        "wizard/beauty_working_days_wizard_views.xml",
        # Menus
        "views/beauty_menus.xml",
    ],
    "demo": [
        "demo/beauty_demo.xml",
    ],
    "application": True,
    "installable": True,
    "license": "LGPL-3",
    "assets": {
        "web._assets_primary_variables": [
            "beauty_salon/static/src/scss/beauty_variables.scss",
        ],
        "web.assets_frontend": [
            "beauty_salon/static/src/scss/beauty_frontend.scss",
        ],
        "web.assets_backend": [
            "beauty_salon/static/src/js/beauty_datetime_patch.js",
        ],
    },
}
