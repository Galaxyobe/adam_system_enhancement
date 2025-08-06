# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, fields, api


class HrEmployeeCategory(models.Model):
    _inherit = 'hr.employee.category'

    # 重写name字段，添加翻译支持
    name = fields.Char(translate=True)
    
    # 重写 _compute_display_name 方法，通过@api.depends_context('lang')来实现多语言显示
    @api.depends_context('lang')
    def _compute_display_name(self):
        for record in self:
            # 直接使用record.name，Odoo会根据当前上下文中的语言环境自动翻译
            record.display_name = record.name