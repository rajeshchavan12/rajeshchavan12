from django.urls import path
from .views import (
    SignUpView, HomeView, TestReportListView, PatientListView, BillListView,
    predict_diabetes
)

urlpatterns = [
    path('signup/', SignUpView.as_view(), name='signup'),
    path('home/', HomeView.as_view(), name='home'),
    path('reports/', TestReportListView.as_view(), name='report_list'),
    path('patients/', PatientListView.as_view(), name='patient_list'),
    path('bills/', BillListView.as_view(), name='bill_list'),
    path('predict/<int:test_report_id>/', predict_diabetes, name='predict_diabetes'),
]
