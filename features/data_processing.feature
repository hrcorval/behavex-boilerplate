Feature: Data Processing
  Validating and transforming structured data

  @smoke
  Scenario Outline: Validate email addresses
    Given I have the email "<email>"
    When I validate it
    Then it should be <validity>

    Examples: Valid emails
      | email                  | validity |
      | user@example.com       | valid    |
      | name.surname@domain.io | valid    |

    Examples: Invalid emails
      | email        | validity |
      | not-an-email | invalid  |
      | @nodomain    | invalid  |
      | nodomain@    | invalid  |

  @regression
  Scenario: Filter even numbers from a list
    Given I have the numbers 1, 2, 3, 4, 5, 6, 7, 8
    When I filter the even numbers
    Then the result should contain 2, 4, 6, 8

  @regression
  Scenario: Calculate the average of a list
    Given I have the numbers 10, 20, 30, 40
    When I calculate the average
    Then the average should be 25.0
