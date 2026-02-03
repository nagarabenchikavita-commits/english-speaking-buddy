from django.db import models
from django.contrib.auth.models import User


class Practice(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    original_sentence = models.TextField()
    corrected_sentence = models.TextField()
    mistake_count = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.original_sentence
