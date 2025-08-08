from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Patient, Doctor, PathologyTest, TestReport, Bill, Transaction

class CustomUserAdmin(UserAdmin):
    pass

class TestReportAdmin(admin.ModelAdmin):
    list_display = ('__str__', 'patient', 'doctor', 'test', 'created_at', 'prediction')
    readonly_fields = ('prediction',)

admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Patient)
admin.site.register(Doctor)
admin.site.register(PathologyTest)
admin.site.register(TestReport, TestReportAdmin)
admin.site.register(Bill)
admin.site.register(Transaction)
