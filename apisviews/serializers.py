from rest_framework import serializers

from .models import Jobs

class JobsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Jobs
        fields = ("title", "description", "location", "posted_at")