# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, fields, api
import logging

_logger = logging.getLogger(__name__)

class ResPartner(models.Model):
    _inherit = 'res.partner'

    # 添加了一个可翻译的名称字段 x_translate_name
    # 该字段默认值为原名称，并支持多语言显示
    x_translate_name = fields.Char(string='Partner Multilingual Name',
                                   translate=True,
                                   store=True,
                                   index=True,
                                   default=lambda self: self.name,
                                   help='The multilingual name of the partner.')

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
    @api.depends_context('lang')
    @api.depends('x_translate_name')
    def _compute_display_name(self):
        super()._compute_display_name()
        for record in self:
            _logger.info("_compute_display_name -> Computed name: %s", record.name)
            # 优先使用翻译后的名称，如果不存在则回退到默认名称
            if record.x_translate_name:
                record.display_name = record.x_translate_name