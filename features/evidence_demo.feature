Feature: Evidence Demo
  Demonstrates attaching images and text evidence to scenario reports.

  @smoke @evidence
  Scenario: Attach a generated chart image as evidence
    Given I generate a simple bar chart
    When I attach it as scenario evidence
    Then the evidence should be linked in the report

  @regression @evidence
  Scenario: Attach multiple evidence items
    Given I have a data table with results
    When I render it as an image and attach it
    And I attach a text summary as evidence
    Then all evidence items should be linked in the report
