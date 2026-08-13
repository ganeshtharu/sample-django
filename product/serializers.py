from .models import ProductItem
from rest_framework import serializers


class ProductSerializer(serializers.ModelSerializer):

    class Meta:
        model =ProductItem
        fields = '__All__'