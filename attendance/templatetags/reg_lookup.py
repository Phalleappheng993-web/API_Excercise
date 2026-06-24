# attendance/templatetags/reg_lookup.py

from django import template

register = template.Library()

@register.filter(name='reg_lookup')
def reg_lookup(dict_data, key):
    return dict_data.get(key, '')