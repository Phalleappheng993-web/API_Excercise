from django.contrib import admin

# Register your models here.
# Pheng pw:Pheng123123
# register admin : Username: Leappheng, Password Pheng1234567890()
# Teacher username:SuPheng pw:Supheng12345!@#
# Username:Chanheng pw:Heng123456789

# accounts/admin.py

from django.contrib import admin
from .models import Profile

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'user_type', 'phone') # បង្ហាញព័ត៌មានលម្អិតក្នុងបញ្ជី
    list_filter = ('user_type',)                  # ងាយស្រួល Filter មើលតាម Role
    search_fields = ('user__username', 'phone')   # ងាយស្រួល Search រកឈ្មោះ