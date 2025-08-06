{
    'name': "Adam's System Enhancement",
    'version': '1.0',
    'category': 'System Enhancement',
    'summary': 'Make company, partner and employee name fields translatable.',
    'description': """
This module makes the company, partner and employee name fields translatable.
    """,
    'author': 'Adam',
    'depends': [
        'base',
        'contacts',
        'hr',
        'hr_org_chart',
    ],
    'data': [
        'views/res_company_form_views.xml',
        'views/res_company_kanban_views.xml',
        'views/res_company_list_views.xml',

        'views/res_partner_form_views.xml',
        'views/res_partner_list_views.xml',

        'views/hr_employee_form_views.xml',
        'views/hr_employee_hierarchy_views.xml',
        'views/hr_employee_kanban_views.xml',
        'views/hr_employee_list_views.xml',
        'views/hr_employee_search_views.xml',

        'views/res_users_form_views.xml',
        'views/res_users_kanban_views.xml',
        'views/res_users_list_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}