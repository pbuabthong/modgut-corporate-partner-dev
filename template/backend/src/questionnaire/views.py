from django.http import FileResponse, JsonResponse, Http404
from django.conf.urls.static import static
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect

from django.conf import settings
from rest_framework.views import APIView, status
from rest_framework.permissions import IsAuthenticated

from questionnaire.models import questionnaire_v2
from mykits.models import lab_test
from partner.models import partner

from app_utils.decorators import enabled_web_config

from questionnaire.serializers import QuestionnaireV2Serailizer

from datetime import datetime
import logging

logging = logging.getLogger(__name__)


class Questionnaire(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get questionnaire by hash_code
        """

        # Find questionnaire from hash_code
        hash_code = request.GET.get("hash_code")
        try:
            partner_obj = partner.objects.get(id=settings.PARTNER_ID)
            if not partner_obj.C1_is_lifestyle_questionnaire_required:
                raise Http404

            questionnaire = lab_test.objects.get(hash_code=hash_code).questionnaire_v2
            if not questionnaire:
                raise questionnaire_v2.DoesNotExist
            return JsonResponse(
                QuestionnaireV2Serailizer(questionnaire).data, status=200
            )
        
        except Http404:
            logging.error(f"C1_is_lifestyle_questionnaire_required is False")
            return JsonResponse({"message": "Lifestyle questionnaire not required."}, status=404)
        
        except questionnaire_v2.DoesNotExist:
            logging.error(f"Questionnaire of hash_code({hash_code}) not found")
            return JsonResponse({"message": "Questionnaire not found"}, status=404)

        except lab_test.DoesNotExist:
            logging.error(f"lab_test of hash_code({hash_code}) not found")
            return JsonResponse({"message": "Lab test not found"}, status=400)

        except Exception as e:
            logging.error(
                f"Error occured on GET hash_code({hash_code})'s questionnaire: {e}"
            )
            return JsonResponse({"message": str(e)}, status=500)

    @method_decorator(csrf_protect)
    @method_decorator(enabled_web_config("C1_is_lifestyle_questionnaire_required"))
    def put(self, request):
        """
        Update questionnaire by page
        """
        questionnaire_id = request.data.get("questionnaire_id", None)
        page = request.data.get("page", None)
        answers = request.data.get("answers", {})

        try:
            # Update questionnaire
            questionnaire = questionnaire_v2.objects.get(id=questionnaire_id)
            for [key, answer] in answers.items():
                if type(answer) == list:
                    answer = "|".join(answer)
                setattr(questionnaire, key, answer)

            # Update finish key
            setattr(questionnaire, f"finish_p{page}", datetime.now())
            questionnaire.save()

            if page == 3:
                # Update finished_questionnaire flag
                lab_test_obj = lab_test.objects.get(questionnaire_v2=questionnaire)
                lab_test_obj.finished_questionnaire = True
                lab_test_obj.save()

            logging.info(f"Questionnaire({questionnaire_id}) updated")
            return JsonResponse({"message": "Questionnaire updated"}, status=200)

        except questionnaire_v2.DoesNotExist:
            logging.error(f"Questionnaire({questionnaire_id}) not found")
            return JsonResponse({"message": "Questionnaire not found"}, status=404)

        except Exception as e:
            logging.error(
                f"Error occured on update questionnaire({questionnaire_id}): {e}"
            )
            return JsonResponse({"message": str(e)}, status=500)


class QuestionnairePaper(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    def get(self, request):
        """
        Get questionnaire template paper
        """
        try:
            # Get questionnaire file
            questionnaire_file = open(
                "static/questionnaire/mg_b2b_questionnaire.pdf", "rb"
            )
            return FileResponse(questionnaire_file, content_type="application/pdf")

        except FileNotFoundError:
            logging.error("Template questionnaire file not found")
            return JsonResponse({"message": "Questionnaire file not found"}, status=404)

        except Exception as e:
            logging.error(f"Error occured on GET questionnaire paper: {e}")
            return JsonResponse({"message": str(e)}, status=500)
