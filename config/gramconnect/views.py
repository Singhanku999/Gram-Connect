from django.shortcuts import render, redirect, get_object_or_404
from .models import State, District, Block, GramPanchayat, Village
from django.contrib.auth.decorators import login_required
from rest_framework import viewsets
from .serializers import (
    StateSerializer, DistrictSerializer, BlockSerializer,
    GramPanchayatSerializer, VillageSerializer
)

def home(request):
    states = State.objects.all().prefetch_related(
        "districts__blocks__panchayats__villages"
    )
    return render(request, "gramconnect/home.html", {"states": states})
 #----API------#


class StateViewSet(viewsets.ModelViewSet):
    queryset = State.objects.all()
    serializer_class = StateSerializer

class DistrictViewSet(viewsets.ModelViewSet):
    queryset = District.objects.all()
    serializer_class = DistrictSerializer

class BlockViewSet(viewsets.ModelViewSet):
    queryset = Block.objects.all()
    serializer_class = BlockSerializer

class GramPanchayatViewSet(viewsets.ModelViewSet):
    queryset = GramPanchayat.objects.all()
    serializer_class = GramPanchayatSerializer

class VillageViewSet(viewsets.ModelViewSet):
    queryset = Village.objects.all()
    serializer_class = VillageSerializer