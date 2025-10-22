from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
            
    def test_serializer_valid_data(self):
        valid_data = {
            'num1': 10.0,
            'num2': 5.0,
            'operator': '+'
        }
        serializer = CalculationSerializer(data=valid_data)
        self.assertTrue(serializer.is_valid())
        
        calculation = serializer.save()
        self.assertEqual(calculation.num1, 10.0)
        self.assertEqual(calculation.num2, 5.0)
        self.assertEqual(calculation.operator, '+')
        self.assertEqual(calculation.result, 15.0)  # Ensure result is calculated
            
    def test_serializer_invalid_data(self):
        invalid_data = {
            'num1': 10.0,
            'num2': 0.0,
            'operator': '/'
        }
        serializer = CalculationSerializer(data=invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)

        invalid_data_type = {
            'num1': "abc",
            'num2': 5.0,
            'operator': '+'
        }

        serializer = CalculationSerializer(data=invalid_data_type)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)

        invalid_missing_data = {
            'num1': 5.0,
            'operator': '+'
        }

        serializer = CalculationSerializer(data=invalid_missing_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num2', serializer.errors)