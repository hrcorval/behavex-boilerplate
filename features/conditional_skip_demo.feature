Feature: Conditional Skip Demo
  Demonstrates programmatic scenario skipping via context.scenario.skip().
  A step checks a runtime condition and skips the scenario if it is not met.

  @regression
  Scenario: Skip when required environment variable is not set
    Given the environment variable "PAYMENT_GATEWAY_URL" is configured
    When I check the payment gateway status
    Then it should respond with a healthy status

  @regression
  Scenario: Skip when minimum data threshold is not met
    Given the dataset has at least 5 items
    When I run the bulk analysis
    Then all items should be processed
