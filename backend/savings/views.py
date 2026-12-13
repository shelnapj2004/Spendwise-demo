from django.shortcuts import render

# Create your views here.
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import SavingsGoal
from .serializers import ContributionSerializer, GoalSerializer


class GoalViewSet(viewsets.ModelViewSet):
    serializer_class = GoalSerializer

    def get_queryset(self):
        return SavingsGoal.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=["get", "post"])
    def contributions(self, request, pk=None):
        goal = self.get_object()  # only the owner's goals can be found
        if request.method == "GET":
            return Response(ContributionSerializer(goal.contributions.all(), many=True).data)
        s = ContributionSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        s.save(goal=goal)
        return Response(GoalSerializer(goal).data, status=status.HTTP_201_CREATED)