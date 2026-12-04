from django.contrib import admin
from.models import Specialization,Doctor,DoctorSchedule,DoctorUnavailability

class DoctorAdmin(admin.ModelAdmin):
    list_display=['name','user','specialization','qualification','consultation_fee','experience','is_active']
    list_filter=['specialization','is_active']
    search_fields=['name','qualification','specialization__name']
    list_editable=['is_active']
    ordering = ['name']
    
class DoctorScheduleAdmin(admin.ModelAdmin):
    list_display = ['doctor', 'weekday', 'start_time', 'end_time', 'slot_duration', 'is_active']
    list_filter = ['weekday', 'is_active', 'doctor']
    list_editable = ['is_active']
    ordering = ['doctor', 'weekday']
    

class DoctorUnavailabilityAdmin(admin.ModelAdmin):
    list_display=['doctor','date','is_full_day','start_time','end_time','status','created_at']
    list_filter=['status','is_full_day','date']
    search_fields=['doctor__name','reason']
    ordering=['-created_at']
# Register your models here.
admin.site.register(Specialization)
admin.site.register(Doctor,DoctorAdmin)
admin.site.register(DoctorSchedule,DoctorScheduleAdmin)
admin.site.register(DoctorUnavailability,DoctorUnavailabilityAdmin)



