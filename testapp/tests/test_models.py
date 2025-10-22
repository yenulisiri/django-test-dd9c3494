from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculation = Calculation.objects.create(
            num1=10.0,
            num2=5.0,
            operator='+',
            result=15.0
        )
        self.assertEqual(calculation.num1, 10.0)
        self.assertEqual(calculation.num2, 5.0)
        self.assertEqual(calculation.operator, '+')
        self.assertEqual(calculation.result, 15.0)
        self.assertEqual(str(calculation), "10.0 + 5.0 = 15.0")
        
    def test_model_validation(self):
        calculation = Calculation(
            num1=10.0,
            num2=5.0,
            operator='x',  # Invalid operator
            result=0.0
        )
        with self.assertRaises(ValidationError):
            calculation.full_clean() # Trigger field validation
            
    def test_model_methods(self):
        calculation = Calculation.objects.create(
            num1=7.5,
            num2=2.5,
            operator='-',
            result=5.0
        )
        self.assertEqual(str(calculation), "7.5 - 2.5 = 5.0")