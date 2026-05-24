Feature: String Utilities
  Common string manipulation operations

  @smoke
  Scenario: Reverse a string
    Given I have the string "hello"
    When I reverse it
    Then the result should be the string "olleh"

  @smoke
  Scenario: Convert string to uppercase
    Given I have the string "hello world"
    When I convert it to uppercase
    Then the result should be the string "HELLO WORLD"

  @smoke
  Scenario: Count words in a sentence
    Given I have the string "the quick brown fox"
    When I count the words
    Then the word count should be 4

  @regression
  Scenario: Check if a string is a palindrome
    Given I have the string "racecar"
    When I check if it is a palindrome
    Then it should be a palindrome

  @regression
  Scenario: Check that a non-palindrome is detected
    Given I have the string "hello"
    When I check if it is a palindrome
    Then it should not be a palindrome
