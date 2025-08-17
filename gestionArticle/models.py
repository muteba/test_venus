from django.db import models

class Article(models.Model):
    designation = models.CharField(max_length =64, verbose_name = "Nom")

    def __str__(self):
        return self.designation

    class Meta:
        verbose_name = "Article"
        verbose_name_plural = "Articles"