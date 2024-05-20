from django.http import FileResponse, JsonResponse, Http404
from django.conf.urls.static import static
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect

from rest_framework.views import APIView, status
from rest_framework.permissions import IsAuthenticated

from questionnaire.models import questionnaire_v2
from mykits.models import lab_test

from app_utils.decorators import enabled_web_config

from questionnaire.serializers import QuestionnaireV2Serailizer

from datetime import datetime
import logging

logging = logging.getLogger(__name__)


class Questionnaire(APIView):
    permission_classes = [IsAuthenticated]

    @method_decorator(csrf_protect)
    @method_decorator(enabled_web_config("C1_is_lifestyle_questionnaire_required"))
    def get(self, request):
        """Get questionnaire by hash_code"""
        # Find questionnaire from hash_code
        hash_code = request.GET.get("hash_code")
        try:
            lab_test_obj = lab_test.objects.get(hash_code=hash_code)
            questionnaire = lab_test_obj.questionnaire_v2
            if not questionnaire:
                raise questionnaire_v2.DoesNotExist
            return JsonResponse(
                QuestionnaireV2Serailizer(
                    questionnaire,
                    context={
                        "finished_questionniare": lab_test_obj.finished_questionnaire
                    },
                ).data,
                status=200,
            )

        except Http404:
            logging.error(f"C1_is_lifestyle_questionnaire_required is False")
            return JsonResponse(
                {"message": "Lifestyle questionnaire not required."}, status=404
            )

        except questionnaire_v2.DoesNotExist:
            logging.error(f"Questionnaire of hash_code({hash_code}) not found")
            return JsonResponse({"message": "Questionnaire not found"}, status=404)

        except lab_test.DoesNotExist:
            logging.error(f"lab_test of hash_code({hash_code}) not found")
            return JsonResponse({"message": "Lab test not found"}, status=400)

        except Exception as e:
            logging.error(
                f"Error occurred on GET hash_code({hash_code})'s questionnaire: {e}"
            )
            return JsonResponse({"message": str(e)}, status=500)

    @method_decorator(csrf_protect)
    @method_decorator(enabled_web_config("C1_is_lifestyle_questionnaire_required"))
    def post(self, request):
        """
        Save the start questionnaire timestamp if not started
        """
        hash_code = request.data.get("hash_code", None)

        try:
            # Get lab_test object
            questionnaire_obj = lab_test.objects.get(
                hash_code=hash_code
            ).questionnaire_v2

            # Check if questionnaire is already started
            if questionnaire_obj.start_qtn:
                logging.error(
                    f"requester({request.user}) tried to start questionnaire({hash_code}). But it's already started."
                )
                return JsonResponse(
                    {
                        "error": "Questionnaire already started",
                        "error_i18n": "questionnaireAlreadyStarted",
                    },
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Start questionnaire
            questionnaire_obj.start_qtn = datetime.now()
            questionnaire_obj.save()

            logging.info(
                f"requester({request.user}) started questionnaire({hash_code})."
            )
            return JsonResponse({"message": "Questionnaire started"})

        except lab_test.DoesNotExist:
            logging.error(f"Lab test of hash_code({hash_code}) not found")
            return JsonResponse(
                {"error": "Lab test not found", "error_i18n": "labTestNotFound"},
                status=status.HTTP_404_NOT_FOUND,
            )

        except questionnaire_v2.DoesNotExist:
            logging.error(f"Questionnaire of hash_code({hash_code}) not found")
            return JsonResponse(
                {
                    "error": "Questionnaire not found",
                    "error_i18n": "questionnaireNotFound",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        except Exception as e:
            logging.error(f"Error occured on start questionnaire({hash_code}): {e}")
            return JsonResponse(
                {"error": str(e), "error_i18n": "cannotStartQuestionnaire"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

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

            # Validate previous page is completed
            questionnaire = questionnaire_v2.objects.get(id=questionnaire_id)
            for i in range(1, page):
                if not getattr(questionnaire, f"finish_p{i}"):
                    logging.error(
                        f"Unable to update questionnaire({questionnaire_id}) on page {page}: Page {i} not completed"
                    )
                    return JsonResponse(
                        {
                            "error": f"Page {i} not completed",
                            "error_i18n": "previousPageNotCompleted",
                            "info": i
                        },
                        status=status.HTTP_400_BAD_REQUEST,
                    )

            # Update questionnaire
            for [key, answer] in answers.items():
                if type(answer) == list:
                    answer = "|".join(answer)
                setattr(questionnaire, key, answer)

            # Update finish key
            setattr(questionnaire, f"finish_p{page}", datetime.now())
            questionnaire.save()

            # Check if questionnaire is finished on submit 3rd page
            if page == 3:

                # On both 1st and 2nd page finished, update finished_questionnaire flag
                if questionnaire.finish_p1 and questionnaire.finish_p2:
                    lab_test_obj = lab_test.objects.get(questionnaire_v2=questionnaire)
                    lab_test_obj.finished_questionnaire = True
                    lab_test_obj.save()
                # Otherwise, return unfinished error
                else:
                    logging.error(
                        f"Unable to finish questionnaire({questionnaire_id}): Not all pages completed"
                    )
                    return JsonResponse(
                        {
                            "error": "Questionnaire not finished",
                            "error_i18n": "questionnaireNotFinished",
                        },
                        status=status.HTTP_400_BAD_REQUEST,
                    )

            logging.info(f"Questionnaire({questionnaire_id}) updated")
            return JsonResponse({"message": "Questionnaire updated"})

        except questionnaire_v2.DoesNotExist:
            logging.error(f"Questionnaire({questionnaire_id}) not found")
            return JsonResponse(
                {
                    "error": "Questionnaire not found",
                    "error_i18n": "questionnaireNotFound",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        except Exception as e:
            logging.error(
                f"Error occured on update questionnaire({questionnaire_id}): {e}"
            )
            return JsonResponse(
                {"error": str(e), "error_i18n": "cannotUpdateQuestionnaire"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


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
