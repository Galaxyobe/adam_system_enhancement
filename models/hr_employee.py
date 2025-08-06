# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
from operator import index

from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    # 修改为一个可翻译的职位字段 job_title
    job_title = fields.Char(translate=True, index=True)

    # 添加了一个可翻译的员工名称字段 x_translate_name
    # 该字段默认值为原名称，并支持多语言显示
    x_translate_name = fields.Char(string='Employee Multilingual Name',
                                   translate=True,
                                   store=True,
                                   index=True,
                                   default=lambda self: self.name,
                                   help='The multilingual name of the employee.')

    # 新增一个计算字段，用于显示名称：如果x_translate_name不为空则使用它，否则使用name
    x_display_name = fields.Char(
        string='Display Multilingual Name',
        compute='_compute_x_display_name',
        store=False,
        help='Display name: uses translated name if available, otherwise uses default name.'
    )

    # 添加工号字段
    x_employee_code = fields.Char(
        string='Employee Code',
        index=True,
        copy=False,
        help='Unique Employee Code'
    )

    @api.depends('name', 'x_translate_name')
    def _compute_x_display_name(self):
        for record in self:
            record.x_display_name = record.x_translate_name if record.x_translate_name else record.name

    @api.constrains('x_employee_code')
    def _check_x_employee_code_unique(self):
        """检查员工工号唯一性"""
        for record in self:
            if record.x_employee_code:
                # 检查是否有其他员工使用了相同的工号
                duplicate = self.env['hr.employee'].search(
                    [
                        ('x_employee_code', '=', record.x_employee_code),
                        ('id', '!=', record.id)
                    ],limit=1)
                if duplicate:
                    raise ValidationError(_("Employee Code: '%s' already exists!") % record.x_employee_code)

    # 重写 _compute_display_name 方法，优先使用多语言的名称
    @api.depends('x_translate_name')
    def _compute_display_name(self):
        for record in self:
            # 优先使用翻译后的名称，如果不存在则回退到默认名称
            record.display_name = record.x_translate_name if record.x_translate_name else record.name
