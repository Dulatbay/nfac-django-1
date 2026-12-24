import datetime

from django.db import models


def create_question_entity(question):
    return Question.objects.create(question_text=question)


def create_choice_entity(question, choice_text):
    return Choice.objects.create(question=question, choice_text=choice_text, votes=0)


class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField(default=datetime.datetime.now)

    def __str__(self):
        return self.question_text


class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)

    def __str__(self):
        return self.choice_text
