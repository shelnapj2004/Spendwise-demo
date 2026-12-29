from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers


class RegisterSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=100)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, validators=[validate_password])

    def validate_email(self, value):
        value = value.lower()
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("An account with this email already exists.")
        return value

    def create(self, data):
        from transactions.models import Category

        user = User.objects.create_user(
            username=data["email"],
            email=data["email"],
            first_name=data["name"],
            password=data["password"],
        )
        income = ["Salary", "Freelance", "Gift", "Other"]
        expense = ["Food", "Housing", "Transport", "Utilities", "Entertainment", "Shopping", "Other"]
        Category.objects.bulk_create(
            [Category(user=user, name=n, type="income") for n in income]
            + [Category(user=user, name=n, type="expense") for n in expense]
        )
        return user


class UserSerializer(serializers.ModelSerializer):
    name = serializers.CharField(source="first_name")

    class Meta:
        model = User
        fields = ("id", "name", "email")
        read_only_fields = ("email",)