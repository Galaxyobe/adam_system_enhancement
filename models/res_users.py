# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, fields,api
import logging

_logger = logging.getLogger(__name__)


class ResUsers(models.Model):
    _inherit = 'res.users'

    # 添加了一个可翻译的用户名称字段 x_translate_name
    # 该字段默认值为原名称，并支持多语言显示
    x_translate_name = fields.Char(string='User Multilingual Name',
                                   translate=True,
                                   store=True,
                                   index=True,
                                   default=lambda self: self.name,
                                   help='The multilingual name of the user.')
    
    # 新增一个计算字段，用于显示名称：如果x_translate_name不为空则使用它，否则使用name
    x_display_name = fields.Char(
        string='Display Multilingual Name',
        compute='_compute_x_display_name',
        store=False,
        help='Display name: uses translated name if available, otherwise uses default name.'
    )

    @api.depends('name', 'x_translate_name')
    def _compute_x_display_name(self):
        for record in self:
            record.x_display_name = record.x_translate_name if record.x_translate_name else record.name

    # 重写 _compute_display_name 方法，优先使用多语言的名称
    @api.depends('x_translate_name')
    def _compute_display_name(self):
        for record in self:
            # 优先使用翻译后的名称，如果不存在则回退到默认名称
            record.display_name = record.x_translate_name or super()._compute_display_name()

    # 重写read方法，name字段优先返回x_display_name
    def read(self, fields=None, load='_classic_read'):
        if fields and 'name' in fields and 'x_translate_name' not in fields:
            fields.append('x_translate_name')
        result = super(ResUsers, self).read(fields, load)
        # 修改逻辑：遍历result列表，当x_translate_name不为空时，将其值赋给name字段
        if isinstance(result, list):
            for record in result:
                if record.get('x_translate_name'):
                    record['name'] = record['x_translate_name']
        elif isinstance(result, dict) and result.get('x_translate_name'):
            result['name'] = result['x_translate_name']
        return result