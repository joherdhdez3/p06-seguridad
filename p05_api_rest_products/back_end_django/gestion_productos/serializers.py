from rest_framework import serializers
from .models import Productos

class ProductoCompletoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Productos
        fields = "__all__"
        read_only_fields = [
        "is_deleted",
        "deleted_at",
        "created_at",
        "modified_at"
        ]

class ProductoParcialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Productos
        fields = "__all__"
        read_only_fields = [
            "is_deleted",
            "deleted_at",
            "created_at",
            "modified_at"
        ]