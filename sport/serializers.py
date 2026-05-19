from rest_framework import serializers

from sport.models import Result, SportEvent


class ResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = Result
        fields = '__all__'


class ResultWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Result
        fields = ['category', 'name', 'time']


class SportEventSerializer(serializers.ModelSerializer):
    results = ResultWriteSerializer(many=True, write_only=True)
    results_categorized = serializers.SerializerMethodField()

    class Meta:
        model = SportEvent
        fields = ['id', 'name', 'distance_m', 'date', 'email', 'created_at', 'results', 'results_categorized']
        read_only_fields = ['id', 'created_at']

    def get_results_categorized(self, obj):
        categorized = {category: [] for category, _ in Result.CATEGORIES}
        for result in obj.results.all():
            categorized[result.category].append(ResultSerializer(result).data)
        return categorized

    def create(self, validated_data):
        results_data = validated_data.pop('results')
        event = SportEvent.objects.create(**validated_data)
        for result_data in results_data:
            Result.objects.create(event=event, **result_data)
        return event
