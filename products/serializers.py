from rest_framework import serializers
from .models import Product, Category

class ProductSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Product
        field = '__all__'

    def validate_description(self, description):
        if description.isnull:
            raise serializers.ValidationError("Write product description")
        return description
    

class CartegorySerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Category
        fields = '__all__'
