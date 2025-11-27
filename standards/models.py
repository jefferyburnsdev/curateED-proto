from django.db import models

class Standard(models.Model):
    title = models.CharField(max_length=200)
    explanation = models.TextField()
    rigor_level = models.CharField(max_length=50)
    pathway = models.CharField(max_length=200)
    external_link = models.URLField()

    def __str__(self):
        return self.title

