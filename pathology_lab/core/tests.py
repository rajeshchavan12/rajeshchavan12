from django.test import TestCase, RequestFactory
from django.urls import reverse
from .models import CustomUser, Patient, Doctor, PathologyTest, TestReport
from .views import predict_diabetes
from django.contrib.auth import get_user_model

User = get_user_model()

class CoreModelTests(TestCase):

    def test_str_methods(self):
        user = User.objects.create_user(username='testuser', password='password')
        doctor = Doctor.objects.create(user=user, specialization='Cardiology')
        patient = Patient.objects.create(user=user, age=50, bmi=25)
        test = PathologyTest.objects.create(name='Blood Test', price=100)
        report = TestReport.objects.create(patient=patient, doctor=doctor, test=test)

        self.assertEqual(str(doctor), f"Dr. {user.get_full_name() or user.username}")
        self.assertEqual(str(patient), user.get_full_name() or user.username)
        self.assertEqual(str(test), 'Blood Test')
        self.assertEqual(str(report), f"Report for {patient} - {test.name}")


class CoreViewTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password', role='patient')
        self.client.login(username='testuser', password='password')

    def test_home_view(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'home.html')


from django.contrib.messages.storage.fallback import FallbackStorage

class PredictionLogicTests(TestCase):

    def setUp(self):
        self.factory = RequestFactory()
        self.doctor_user = User.objects.create_user(username='doc', password='pw')
        self.patient_user = User.objects.create_user(username='pat', password='pw')
        self.doctor = Doctor.objects.create(user=self.doctor_user)
        self.patient = Patient.objects.create(user=self.patient_user, age=50, bmi=25)
        self.test = PathologyTest.objects.create(name='Glucose Test', price=50)
        self.report = TestReport.objects.create(
            patient=self.patient,
            doctor=self.doctor,
            test=self.test,
            results={'glucose_level': 150, 'hba1c': 7.0}
        )

    def test_predict_diabetes_view(self):
        request = self.factory.get(reverse('predict_diabetes', args=[self.report.id]))
        request.user = self.doctor_user # A doctor should be able to trigger this

        # Add message middleware
        setattr(request, 'session', 'session')
        messages = FallbackStorage(request)
        setattr(request, '_messages', messages)

        response = predict_diabetes(request, self.report.id)

        self.assertEqual(response.status_code, 302) # Should redirect
        self.assertIsNotNone(TestReport.objects.get(id=self.report.id).prediction)
