
from django.contrib import admin
from .models import Requirement, TestCase


@admin.register(Requirement)
class RequirementAdmin(admin.ModelAdmin):
    list_display = ("id", "description", "created_at")
    search_fields = ("description",)


@admin.register(TestCase)
class TestCaseAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "test_type",
        "requirement",
    )
    list_filter = ("test_type",)
    search_fields = ("title", "expected_result")
