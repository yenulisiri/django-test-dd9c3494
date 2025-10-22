from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer

class CalculatorAPIView(APIView):
    """
    API endpoint for performing calculations.
    """
    current_result = 0.0

    def get(self, request):
        """
        Returns the current result.
        """
        return Response({"current_result": self.current_result}, status=status.HTTP_200_OK)

    def post(self, request):
        """
        Performs a calculation and updates the current result.
        """
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            self.current_result = serializer.data['result']
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request):
        """
        Clears the current result.
        """
        self.current_result = 0.0
        return Response({"message": "Calculator cleared."}, status=status.HTTP_204_NO_CONTENT)