Feature: Error Demo
  Scenarios that produce unexpected runtime errors (not assertion failures).
  These demonstrate how BehaveX captures and reports step exceptions.

  @error
  Scenario: AttributeError on None value
    Given I have an uninitialized variable
    When I try to call a method on it
    Then the result should be available

  @error
  Scenario: KeyError accessing missing dictionary key
    Given I have an empty dictionary
    When I access a key that does not exist
    Then the value should be returned

  @error
  Scenario: TypeError from invalid operation
    Given I have the string "hello"
    When I try to add a number to it
    Then the result should be available
