from django.urls import path
from .views import DoctorListView,SpecializationListView,DoctorDetailView,DoctorScheduleListView,AvailableSlotsView,DoctorUnavailabilityCreateView

urlpatterns = [
    path('', DoctorListView.as_view(), name='doctor-list'),
    path('specializations/', SpecializationListView.as_view(), name='specialization-list'),
    path('schedules/', DoctorScheduleListView.as_view(), name='doctor-schedules'),
    path('<int:pk>/',DoctorDetailView.as_view(),name='doctor-detail'),
    path('<int:pk>/available-slots/',AvailableSlotsView.as_view(),name='available-slots'),
    path('unavailability/',DoctorUnavailabilityCreateView.as_view(),name='doctor-unavailability',),
]