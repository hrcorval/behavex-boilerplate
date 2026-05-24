# -*- coding: utf-8 -*-
import os
import re
import struct
import zlib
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


# --- Error demo steps ---

@given("I have an uninitialized variable")
def step_uninitialized_variable(context):
    context.uninitialized = None


@when("I try to call a method on it")
def step_call_method_on_none(context):
    context.uninitialized.upper()  # AttributeError — intentional


@given("I have an empty dictionary")
def step_empty_dict(context):
    context.data = {}


@when("I access a key that does not exist")
def step_missing_key(context):
    context.result = context.data["missing_key"]  # KeyError — intentional


@when("I try to add a number to it")
def step_add_number_to_string(context):
    context.result = context.string + 42  # TypeError — intentional


@then("the result should be available")
def step_result_available(context):
    assert context.result is not None


@then("the value should be returned")
def step_value_returned(context):
    assert context.result is not None


# --- Evidence demo steps ---

def _make_png(width: int, height: int, pixels) -> bytes:
    """Generate a minimal valid PNG from a pixel callback: pixels(x, y) -> (r, g, b)."""
    def chunk(tag: bytes, data: bytes) -> bytes:
        return (
            struct.pack(">I", len(data))
            + tag
            + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        )

    ihdr = chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))

    raw = b""
    for y in range(height):
        raw += b"\x00"  # filter: None
        for x in range(width):
            raw += bytes(pixels(x, y))

    idat = chunk(b"IDAT", zlib.compress(raw))
    iend = chunk(b"IEND", b"")
    return b"\x89PNG\r\n\x1a\n" + ihdr + idat + iend


def _bar_chart_png(width=320, height=200) -> bytes:
    """Render a simple 4-bar chart as a PNG using stdlib only."""
    bars = [("smoke", 10, (70, 130, 180)), ("regression", 17, (60, 179, 113)),
            ("failing", 2, (220, 80, 80)), ("skipped", 3, (200, 160, 50))]
    max_val = max(v for _, v, _ in bars)
    bar_w = width // (len(bars) * 2)
    bg = (245, 245, 245)

    def pixel(x, y):
        chart_y = height - 20  # bottom margin
        for i, (_, val, color) in enumerate(bars):
            bx = i * (bar_w * 2) + bar_w // 2
            bar_h = int((val / max_val) * (chart_y - 20))
            if bx <= x < bx + bar_w and chart_y - bar_h <= y < chart_y:
                return color
        return bg

    return _make_png(width, height, pixel)


def _table_png(rows, width=400, height=None) -> bytes:
    """Render a simple table as a PNG."""
    row_h = 24
    height = height or (row_h * (len(rows) + 1) + 10)
    header_bg = (70, 130, 180)
    row_bg = (255, 255, 255)
    alt_bg = (240, 240, 255)
    border = (180, 180, 200)

    def pixel(x, y):
        row_idx = y // row_h
        if y % row_h == 0 or x == 0 or x == width - 1:
            return border
        if row_idx == 0:
            return header_bg
        return alt_bg if row_idx % 2 == 0 else row_bg

    return _make_png(width, height, pixel)


@given("I generate a simple bar chart")
def step_generate_chart(context):
    context.chart_png = _bar_chart_png()


@when("I attach it as scenario evidence")
def step_attach_chart(context):
    path = os.path.join(context.evidence_path, "bar_chart.png")
    with open(path, "wb") as f:
        f.write(context.chart_png)


@then("the evidence should be linked in the report")
def step_evidence_linked(context):
    evidence_files = os.listdir(context.evidence_path)
    assert len(evidence_files) > 0, "No evidence files were attached"


@given("I have a data table with results")
def step_data_table(context):
    context.table_rows = [
        ("Scenario", "Status", "Duration"),
        ("Login smoke test", "passed", "1.2s"),
        ("Checkout flow", "passed", "3.4s"),
        ("Payment error handling", "failed", "0.8s"),
    ]


@when("I render it as an image and attach it")
def step_render_table(context):
    png = _table_png(context.table_rows)
    path = os.path.join(context.evidence_path, "results_table.png")
    with open(path, "wb") as f:
        f.write(png)


@when("I attach a text summary as evidence")
def step_attach_text(context):
    path = os.path.join(context.evidence_path, "summary.txt")
    with open(path, "w") as f:
        f.write("Test run summary\n")
        f.write("================\n")
        for row in context.table_rows[1:]:
            f.write(f"  {row[0]}: {row[1]} ({row[2]})\n")


@then("all evidence items should be linked in the report")
def step_all_evidence_linked(context):
    evidence_files = os.listdir(context.evidence_path)
    assert len(evidence_files) >= 2, f"Expected at least 2 evidence files, got {evidence_files}"


# --- Conditional skip steps ---

@given('the environment variable "{var_name}" is configured')
def step_env_var_configured(context, var_name):
    if not os.environ.get(var_name):
        context.scenario.skip(reason=f"Environment variable {var_name!r} is not set in this environment")


@when("I check the payment gateway status")
def step_check_gateway(context):
    context.result = {"status": "healthy"}


@then("it should respond with a healthy status")
def step_assert_healthy(context):
    assert context.result.get("status") == "healthy"


@given("the dataset has at least {minimum:d} items")
def step_dataset_minimum(context, minimum):
    context.dataset = []  # empty dataset — triggers skip
    if len(context.dataset) < minimum:
        context.scenario.skip(
            reason=f"Dataset has {len(context.dataset)} items; minimum required is {minimum}"
        )


@when("I run the bulk analysis")
def step_bulk_analysis(context):
    context.result = [item * 2 for item in context.dataset]


@then("all items should be processed")
def step_all_processed(context):
    assert len(context.result) == len(context.dataset)
