import datetime
from time import timezone

import detetime
from django.test import TestCase
from django.urls import reverse

from polls.models import Question, create_question_entity


# Create your tests here.
class QuestionModelTests(TestCase):
    def test_question_text(self):
        tmp_question = Question(question_text="Test Question", pub_date=datetime.datetime.now)
        self.assertIs(tmp_question.question_text, "Test Question")

    # def test_questions(self):
    #     question = create_question_entity("Past question.")
    #     response = self.client.get(reverse("polls:index"))
    #     self.assertQuerySetEqual(
    #         response.context["questions"],
    #         [question],
    #     )


