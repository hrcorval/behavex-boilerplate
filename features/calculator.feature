Feature: Calculator
  Basic arithmetic operations

  @smoke
  Scenario: Add two positive numbers
    Given I have the number 5
    And I have the number 3
    When I add them
    Then the result should be 8

  @smoke
  Scenario: Subtract two numbers
    Given I have the number 10
    And I have the number 4
    When I subtract the second from the first
    Then the result should be 6

  @regression
  Scenario: Multiply two numbers
    Given I have the number 7
    And I have the number 6
    When I multiply them
    Then the result should be 42

  @regression
  Scenario: Divide two numbers
    Given I have the number 15
    And I have the number 3
    When I divide the first by the second
    Then the result should be 5

  @regression
  Scenario: Divide by zero raises an error
    Given I have the number 10
    And I have the number 0
    When I attempt to divide the first by the second
    Then an error should be raised
