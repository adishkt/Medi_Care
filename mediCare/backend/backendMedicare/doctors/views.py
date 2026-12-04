from django.shortcuts import render
from rest_framework.generics import ListAPIView,RetrieveAPIView
from .models import Doctor,Specialization,DoctorSchedule
from .serializers import DoctorSerializer,SpecializationSerializer,DoctorScheduleSerializer,DoctorUnavailabilitySerializer
from django.db.models import Q
from datetime import datetime,date
from rest_framework.response import Response
from rest_framework import status
from .utils import generate_time_slots
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.generics import CreateAPIView


class DoctorListView(ListAPIView):
    serializer_class = DoctorSerializer
    
    def get_queryset(self):
        queryset = Doctor.objects.filter(is_active=True)
        specialization_id=self.request.query_params.get('specialization')
        search=self.request.query_params.get('search')
        
        if specialization_id:
            queryset=queryset.filter(specialization_id=specialization_id)
            
        if search:
            queryset=queryset.filter(Q(name__icontains=search)|Q(specialization__name__icontains=search)|Q(qualification__icontains=search))
            
        
        return queryset


class SpecializationListView(ListAPIView):
    queryset=Specialization.objects.all()
    serializer_class=SpecializationSerializer    
    
    

class DoctorDetailView(RetrieveAPIView):
    queryset=Doctor.objects.filter(is_active=True)
    serializer_class=DoctorSerializer
    
    
class DoctorScheduleListView(ListAPIView):
    serializer_class=DoctorScheduleSerializer
    
    def get_queryset(self):
        queryset=DoctorSchedule.objects.filter(is_active=True)
        doctor_id=self.request.query_params.get('doctor')
        if queryset:
            queryset=queryset.filter(doctor_id=doctor_id)
            
        return queryset
    
    

class AvailableSlotsView(APIView):
    def get(self,request,pk):
        date_string=request.query_params.get('date')
        
        if not date_string:
            return Response({"error":"Date is required"},status=status.HTTP_400_BAD_REQUEST)
        try:
            selected_date=datetime.strptime(date_string,"%Y-%m-%d").date()
            if selected_date < date.today():
                return Response({"error": "Cannot view appointment slots for past dates"},status=status.HTTP_400_BAD_REQUEST)
        except ValueError:
            return Response({"error":"Invalid date format. Use YYYY-MM-DD",},status=status.HTTP_400_BAD_REQUEST)
        
        
        doctor = Doctor.objects.filter(id=pk,is_active=True).first()

        if not doctor:
            return Response(
                {"error": "Doctor not found or inactive"},
                status=status.HTTP_404_NOT_FOUND
            )
        weekday=selected_date.weekday()
        
        
        schedule=DoctorSchedule.objects.filter(doctor_id=pk,weekday=weekday,is_active=True).first()
        
        if not schedule:
            return Response({
                "doctor_id": pk,
                "date": date_string,
                "available_slots": []
            })
            
        
        slots=generate_time_slots(schedule.start_time,schedule.end_time,schedule.slot_duration)
        
        return Response({
            "doctor_id": pk,
            "date": date_string,
            "weekday": selected_date.strftime("%A"),
            "available_slots": slots
        })
        
    
class DoctorUnavailabilityCreateView(CreateAPIView):
    serializer_class=DoctorUnavailabilitySerializer
    permission_classes=[IsAuthenticated]
    
    def perform_create(self,serializer):
        doctor=Doctor.objects.get(user=self.request.user)
        serializer.save(doctor=doctor)