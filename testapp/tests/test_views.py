from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculate_url = reverse('calculate')
            
    def test_get_endpoint(self):
        response = self.client.get(self.calculate_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, {"current_result": 0.0})

    def test_post_endpoint_addition(self):
        data = {
            'num1': 15.75,
            'num2': 3.25,
            'operator': '+'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 19.0)

    def test_post_endpoint_subtraction_mixed_signs(self):
        data = {
            'num1': 5.0,
            'num2': -3.0,
            'operator': '-'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 8.0)

    def test_post_endpoint_multiplication(self):
        data = {
            'num1': 12.3,
            'num2': 4.5,
            'operator': '*'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 55.35)

    def test_post_endpoint_division(self):
        data = {
            'num1': 10.5,
            'num2': 2.5,
            'operator': '/'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 4.2)
        
    def test_post_endpoint_invalid_input(self):
        data = {
            'num1': 10.0,
            'num2': 'invalid_number',
            'operator': '+'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data) # Check for the specific error key

    def test_post_endpoint_missing_input(self):
        data = {
            'num1': 5.5,
            'operator': '+'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data) # Check for the specific error key

    def test_post_endpoint_division_by_zero(self):
        data = {
            'num1': 5.0,
            'num2': 0.0,
            'operator': '/'
        }
        response = self.client.post(self.calculate_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)

    def test_delete_endpoint(self):
        response = self.client.delete(self.calculate_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(response.data, {"message": "Calculator cleared."})

        response = self.client.get(self.calculate_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, {"current_result": 0.0})