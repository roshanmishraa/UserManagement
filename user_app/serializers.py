from rest_framework import serializers
from .models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'date_joined']
        read_only_fields = ['id', 'date_joined']

    def validate_email(self, value):
        """
        Check that the email is unique (case-insensitive)
        """
        if User.objects.filter(email__iexact=value).exists():
            if self.instance and self.instance.email.lower() == value.lower():
                return value
            raise serializers.ValidationError("A user with this email already exists.")
        return value

    def validate_username(self, value):
        """
        Check that the username is unique
        """
        if User.objects.filter(username=value).exists():
            if self.instance and self.instance.username == value:
                return value
            raise serializers.ValidationError("A user with this username already exists.")
        return value