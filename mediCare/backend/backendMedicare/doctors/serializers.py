from rest_framework import serializers
from .models import Specialization,Doctor,DoctorSchedule,DoctorUnavailability

class SpecializationSerializer(serializers.ModelSerializer):
    
    class Meta:
        model=Specialization
        fields=['id','name']
        

class DoctorSerializer(serializers.ModelSerializer):
    specialization=SpecializationSerializer()
    image=serializers.ImageField(read_only=True)
    
    class Meta:
        model=Doctor
        fields=['id','name','specialization','qualification','phone','experience','consultation_fee','description','image','is_active']
        

class DoctorScheduleSerializer(serializers.ModelSerializer):
    doctor_name=serializers.CharField(source='doctor.name',read_only=True)
    weekday_name=serializers.CharField(source='get_weekday_display',read_only=True)
    class Meta:
        model = DoctorSchedule
        fields = [
            'id',
            'doctor',
            'doctor_name',
            'weekday',
            'weekday_name',
            'start_time',
            'end_time',
            'slot_duration',
            'is_active'
        ]
        


class DoctorUnavailabilitySerializer(serializers.ModelSerializer):
    class Meta:
        model=DoctorUnavailability
        fields=['id','doctor','date','is_full_day','start_time','end_time','reason','status','created_at']
        read_only_fields=['id','doctor','status','created_at']
        
    def validate(self,data):
        is_full_day=data.get('is_full_day',True)
        start_time=data.get('start_time')
        end_time=data.get('end_time')
        
        if not is_full_day:
            if not start_time or not end_time:
                raise serializers.ValidationError("Start time and end time are required for partial-day leave.")
            
            if start_time>=end_time:
                raise serializers.ValidationError("End time must be later than start time.")
            
        return data
        