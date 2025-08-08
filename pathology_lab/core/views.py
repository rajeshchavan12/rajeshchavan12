from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView
from django.views.generic.base import TemplateView
from .forms import CustomUserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin

class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'

from django.views.generic.list import ListView
from .models import TestReport

class HomeView(LoginRequiredMixin, TemplateView):
    template_name = "home.html"

from .models import Patient

class TestReportListView(LoginRequiredMixin, ListView):
    model = TestReport
    template_name = 'patient/report_list.html'
    context_object_name = 'reports'

    def get_queryset(self):
        # Filter reports for the current patient
        return TestReport.objects.filter(patient__user=self.request.user)

class PatientListView(LoginRequiredMixin, ListView):
    model = Patient
    template_name = 'doctor/patient_list.html'
    context_object_name = 'patients'

    def get_queryset(self):
        # For now, show all patients to any doctor.
        # Later, this could be restricted to patients assigned to the doctor.
        return Patient.objects.all()

from .models import Bill

class BillListView(LoginRequiredMixin, ListView):
    model = Bill
    template_name = 'patient/bill_list.html'
    context_object_name = 'bills'

    def get_queryset(self):
        return Bill.objects.filter(patient__user=self.request.user)

import joblib
import pandas as pd
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages

# Load the model when the app starts
MODEL_PATH = '/app/scripts/diabetes_model.joblib'
MODEL = joblib.load(MODEL_PATH)

def predict_diabetes(request, test_report_id):
    report = get_object_or_404(TestReport, pk=test_report_id)

    if not report.results or not report.patient.age or not report.patient.bmi:
        messages.error(request, "Report is missing results, or patient is missing age/BMI.")
        return redirect('patient_list')

    try:
        data_to_predict = pd.DataFrame({
            'glucose_level': [report.results.get('glucose_level', 0)],
            'hba1c': [report.results.get('hba1c', 0)],
            'age': [report.patient.age],
            'bmi': [report.patient.bmi]
        })

        prediction_proba = MODEL.predict_proba(data_to_predict)[:, 1]
        prediction = prediction_proba[0]

        report.prediction = prediction
        report.save()

        messages.success(request, f"Prediction successful. Likelihood of diabetes: {prediction:.2%}")
    except Exception as e:
        messages.error(request, f"An error occurred during prediction: {e}")

    return redirect('patient_list')
