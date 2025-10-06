from rest_framework import serializers
from .models import State, District, Block, GramPanchayat, Village

class VillageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Village
        fields = ['id', 'village_name', 'status', 'created_on', 'updated_on']

class GramPanchayatSerializer(serializers.ModelSerializer):
    villages = VillageSerializer(many=True, read_only=True)

    class Meta:
        model = GramPanchayat
        fields = "__all__"

class BlockSerializer(serializers.ModelSerializer):
    panchayats = GramPanchayatSerializer(many=True, read_only=True)

    class Meta:
        model = Block
        fields = "__all__"

class DistrictSerializer(serializers.ModelSerializer):
    blocks = BlockSerializer(many=True, read_only=True)

    class Meta:
        model = District
        fields = "__all__"

class StateSerializer(serializers.ModelSerializer):
    districts = DistrictSerializer(many=True, read_only=True)

    class Meta:
        model = State
        fields = "__all__"
