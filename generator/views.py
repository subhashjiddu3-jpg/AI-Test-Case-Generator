
import csv

from django.shortcuts import render
from django.http import HttpResponse

from .models import Requirement, TestCase


def generate_test_cases(requirement_text):
    """
    Generate test cases locally using Python rules.
    No external API or payment is required.
    """

    text = requirement_text.lower()

    if "email" in text or "register" in text or "registration" in text:
        return [
            {
                "title": "Verify registration with a valid email and password",
                "type": "Positive",
                "expected": "The system should accept valid registration details and create the user account."
            },
            {
                "title": "Verify registration with an email missing @ symbol",
                "type": "Negative",
                "expected": "The system should reject the invalid email address and display an error message."
            },
            {
                "title": "Verify registration with an email missing domain",
                "type": "Negative",
                "expected": "The system should reject an email address with an invalid domain."
            },
            {
                "title": "Verify registration with an empty email address",
                "type": "Boundary",
                "expected": "The system should reject the empty email field and request a valid email address."
            },
            {
                "title": "Verify registration with an empty password",
                "type": "Negative",
                "expected": "The system should reject the registration and display a password-required message."
            }
        ]

    return [
        {
            "title": "Verify the requirement with valid input",
            "type": "Positive",
            "expected": "The system should accept valid input and produce the expected result."
        },
        {
            "title": "Verify the requirement with invalid input",
            "type": "Negative",
            "expected": "The system should reject invalid input and display an appropriate error."
        },
        {
            "title": "Verify the requirement with empty input",
            "type": "Negative",
            "expected": "The system should handle empty input correctly."
        },
        {
            "title": "Verify minimum input boundary",
            "type": "Boundary",
            "expected": "The system should handle minimum boundary values correctly."
        },
        {
            "title": "Verify maximum input boundary",
            "type": "Boundary",
            "expected": "The system should handle maximum boundary values correctly."
        }
    ]


def home(request):
    requirement_text = ""
    test_cases = []
    error = ""

    if request.method == "POST":
        requirement_text = request.POST.get(
            "requirement", ""
        ).strip()

        if not requirement_text:
            error = "Please enter a software requirement."

        else:
            try:
                # Generate test cases locally
                test_cases = generate_test_cases(
                    requirement_text
                )

                # Save requirement
                requirement = Requirement.objects.create(
                    description=requirement_text
                )

                # Save test cases in database
                for test in test_cases:
                    TestCase.objects.create(
                        requirement=requirement,
                        title=test["title"],
                        test_type=test["type"],
                        expected_result=test["expected"]
                    )

            except Exception as e:
                print("GENERATION ERROR:", repr(e))
                test_cases = []
                error = f"Test case generation failed: {e}"

    return render(
        request,
        "generator/home.html",
        {
            "requirement": requirement_text,
            "test_cases": test_cases,
            "error": error
        }
    )


def export_csv(request):
    requirement = Requirement.objects.order_by(
        "-created_at"
    ).first()

    if not requirement:
        return HttpResponse("No test cases available.")

    test_cases = requirement.test_cases.all()

    response = HttpResponse(
        content_type="text/csv"
    )

    response["Content-Disposition"] = (
        'attachment; filename="test_cases.csv"'
    )

    writer = csv.writer(response)

    writer.writerow([
        "Test Case ID",
        "Test Case Title",
        "Test Type",
        "Expected Result"
    ])

    for index, test in enumerate(test_cases, start=1):
        writer.writerow([
            f"TC{index}",
            test.title,
            test.test_type,
            test.expected_result
        ])

    return response
