Feature: Manual Scenarios Demo
  Scenarios tagged MANUAL are non-automated test cases.
  They appear in reports but are never executed by the runner.
  The environment hook calls scenario.skip() when it detects the MANUAL tag.

  @MANUAL
  Scenario: Verify UI layout on mobile viewport
    Given the user is on the dashboard page
    When they resize the browser to 375px width
    Then all widgets should reflow without overlap

  @MANUAL
  Scenario: Confirm email is received after registration
    Given a new user completes registration
    When the system sends a confirmation email
    Then the user receives it within 2 minutes

  @MANUAL
  Scenario: Validate printed report formatting
    Given a user exports the monthly report as PDF
    When they open it in a PDF viewer
    Then all tables and charts should render correctly
