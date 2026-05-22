# -*- coding: utf-8 -*-
"""ir_ui_menu model"""
from odoo import  models


class IrUiMenu(models.Model):
    """ir_ui_menu model"""
    _inherit = 'ir.ui.menu'

    def _filter_visible_menus(self):
        """ Filter visible menus """
        res = super()._filter_visible_menus()
        hidden_menu_ids = self.env.user.hide_menus_ids
        self.env.registry.clear_cache()
        return res - hidden_menu_ids
