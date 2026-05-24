Feature: Failing Demo
  Intentionally failing scenarios to demonstrate failure reporting

  @failing
  Scenario: This scenario always fails
    Given I have the number 2
    And I have the number 2
    When I add them
    Then the result should be 5

  @failing
  Scenario: Incorrect string expectation
    Given I have the string "hello"
    When I reverse it
    Then the result should be the string "hello"
