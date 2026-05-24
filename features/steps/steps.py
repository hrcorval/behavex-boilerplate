# -*- coding: utf-8 -*-
import re
from behave import given, when, then


# --- Calculator steps ---

@given("I have the number {value:d}")
def step_have_number(context, value):
    if not hasattr(context, "numbers"):
        context.numbers = []
    context.numbers.append(value)


@when("I add them")
def step_add(context):
    context.result = context.numbers[0] + context.numbers[1]


@when("I subtract the second from the first")
def step_subtract(context):
    context.result = context.numbers[0] - context.numbers[1]


@when("I multiply them")
def step_multiply(context):
    context.result = context.numbers[0] * context.numbers[1]


@when("I divide the first by the second")
def step_divide(context):
    context.result = context.numbers[0] / context.numbers[1]


@when("I attempt to divide the first by the second")
def step_divide_attempt(context):
    try:
        context.result = context.numbers[0] / context.numbers[1]
        context.error = None
    except ZeroDivisionError as e:
        context.error = e


@then("the result should be {expected:g}")
def step_assert_result(context, expected):
    assert context.result == expected, f"Expected {expected}, got {context.result}"


@then("an error should be raised")
def step_assert_error(context):
    assert context.error is not None, "Expected an error but none was raised"


# --- String utility steps ---

@given('I have the string "{value}"')
def step_have_string(context, value):
    context.string = value


@when("I reverse it")
def step_reverse(context):
    context.result = context.string[::-1]


@when("I convert it to uppercase")
def step_uppercase(context):
    context.result = context.string.upper()


@when("I count the words")
def step_count_words(context):
    context.result = len(context.string.split())


@when("I check if it is a palindrome")
def step_check_palindrome(context):
    context.is_palindrome = context.string == context.string[::-1]


@then('the result should be the string "{expected}"')
def step_assert_string(context, expected):
    assert context.result == expected, f"Expected '{expected}', got '{context.result}'"


@then("the word count should be {expected:d}")
def step_assert_word_count(context, expected):
    assert context.result == expected, f"Expected {expected} words, got {context.result}"


@then("it should be a palindrome")
def step_assert_palindrome(context):
    assert context.is_palindrome, f"'{context.string}' is not a palindrome"


@then("it should not be a palindrome")
def step_assert_not_palindrome(context):
    assert not context.is_palindrome, f"'{context.string}' is a palindrome"


# --- Data processing steps ---

@given('I have the email "{email}"')
def step_have_email(context, email):
    context.email = email


@when("I validate it")
def step_validate_email(context):
    pattern = r'^[^@\s]+@[^@\s]+\.[^@\s]+$'
    context.is_valid = bool(re.match(pattern, context.email))


@then("it should be valid")
def step_assert_valid(context):
    assert context.is_valid, f"Expected '{context.email}' to be valid"


@then("it should be invalid")
def step_assert_invalid(context):
    assert not context.is_valid, f"Expected '{context.email}' to be invalid"


@given("I have the numbers {numbers}")
def step_have_numbers(context, numbers):
    context.number_list = [int(n.strip()) for n in numbers.split(",")]


@when("I filter the even numbers")
def step_filter_even(context):
    context.result = [n for n in context.number_list if n % 2 == 0]


@then("the result should contain {expected}")
def step_assert_contains(context, expected):
    expected_list = [int(n.strip()) for n in expected.split(",")]
    assert context.result == expected_list, f"Expected {expected_list}, got {context.result}"


@when("I calculate the average")
def step_calculate_average(context):
    context.result = sum(context.number_list) / len(context.number_list)


@then("the average should be {expected:g}")
def step_assert_average(context, expected):
    assert context.result == expected, f"Expected {expected}, got {context.result}"
