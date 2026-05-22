# -*- coding: utf-8 -*-
"""Res Users Model"""
from odoo import  fields, models, api


class ResUsers(models.Model):
    """Res Users inherit model"""
    _inherit = "res.users"


    hide_menus_ids = fields.Many2many('ir.ui.menu','child_id')


