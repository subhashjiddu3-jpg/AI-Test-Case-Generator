
from django.db import models


class Requirement(models.Model):
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.description[:50]


class TestCase(models.Model):
    requirement = models.ForeignKey(
        Requirement,
        on_delete=models.CASCADE,
        related_name="test_cases"
    )

    title = models.CharField(max_length=200)
    test_type = models.CharField(max_length=50)
    expected_result = models.TextField()

    def __str__(self):
        return self.title
