from rest_framework import serializers

from mykits.models import lab_test
from questionnaire.models import questionnaire_v2


class QuestionnaireV2Serailizer(serializers.ModelSerializer):
    finished_questionnaire = serializers.SerializerMethodField()

    class Meta:
        model = questionnaire_v2
        fields = [
            "id",
            "start_qtn",
            "finish_p1",
            "finish_p2",
            "finish_p3",
            "finished_questionnaire",
            "q1_1",
            "q1_2",
            "q1_3",
            "q1_4",
            "q1_5",
            "q1_6",
            "q1_7",
            "q1_8",
            "q1_9",
            "q1_10",
            "q2_1",
            "q2_2",
            "q2_3",
            "q2_4",
            "q2_5",
            "q3_1",
            "q3_2",
            "q3_3",
            "q3_4",
            "q3_5",
            "q3_7",
            "q3_6",
            "q3_8",
            "q3_9",
        ]

    def get_finished_questionnaire(self, obj):
        """
        Get finished questionnaire status from context
        """
        return self.context.get("finished_questionniare", False)
