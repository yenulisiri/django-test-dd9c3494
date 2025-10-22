from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'num1', 'num2', 'operator', 'result']
        read_only_fields = ['result']  # Result is calculated in the view

    def validate(self, data):
        """
        Check that num1 and num2 are valid numbers.
        Check that division by zero does not occur.
        """
        num1 = data.get('num1')
        num2 = data.get('num2')
        operator = data.get('operator')

        if not isinstance(num1, (int, float)):
            raise serializers.ValidationError("num1 must be a number.")
        if not isinstance(num2, (int, float)):
            raise serializers.ValidationError("num2 must be a number.")

        if operator == '/' and num2 == 0:
            raise serializers.ValidationError("Division by zero is not allowed.")

        return data

    def create(self, validated_data):
        num1 = validated_data['num1']
        num2 = validated_data['num2']
        operator = validated_data['operator']
        
        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            result = num1 / num2
        else:
            raise serializers.ValidationError("Invalid operator.")
        
        validated_data['result'] = result  # Set the calculated result
        return super().create(validated_data)