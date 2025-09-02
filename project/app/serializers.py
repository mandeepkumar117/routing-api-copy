from rest_framework import serializers
from .models import *


# class Stu_serealizers(serializers.Serializer):
#     id=serializers.IntegerField(read_only=True)
#     stu_name=serializers.CharField(max_length=50)
#     stu_email=serializers.EmailField()
#     stu_contact=serializers.IntegerField()
#     stu_city=serializers.CharField(max_length=50)
    
#     def create(self, validated_data):        
#         return Student.objects.create(**validated_data)

#     def update(self, instance, validated_data):       
#         instance.stu_name = validated_data.get('name', instance.stu_name)
#         instance.stu_email = validated_data.get('email', instance.stu_email)
#         instance.stu_contact = validated_data.get('contact', instance.stu_contact)
#         instance.stu_city = validated_data.get('city', instance.stu_city)        
#         instance.save()
#         return instance


class Stu_serealizers(serializers.ModelSerializer):
    class Meta:
        model= Student
        fields=['stu_name','stu_email','stu_contact','stu_city']

class Cybrom_serializers(serializers.ModelSerializer):
    class Meta:
        model= Cybrom
        fields=['stu_name','stu_email','stu_contact','stu_city']

class Employee_Seializers(serializers.ModelSerializer):
    class Meta:
        model= Employee
        fields=['stu_name','stu_email','stu_contact','stu_city']

class Cart_serializers(serializers.ModelSerializer):
    class Meta:
        model= Cart
        fields=['stu_name','stu_email','stu_contact','stu_city']

class Coching_serializers(serializers.ModelSerializer):
    class Meta:
        model= Coching
        fields=['stu_name','stu_email','stu_contact','stu_city']

