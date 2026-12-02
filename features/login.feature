
Feature: SauceDemo Login

  @smoke @login
  Scenario: Login with valid credentials
    Given I am on the SauceDemo login page
    When I enter username "standard_user" and password "secret_sauce"
    And I click the login button
    Then I should see the products page

  @regression @login
  Scenario: Login with invalid password
    Given I am on the SauceDemo login page
    When I enter username "standard_user" and password "wrong_password"
    And I click the login button
    Then I should see the login error message

  @regression @login
  Scenario: Login with locked out user
    Given I am on the SauceDemo login page
    When I enter username "locked_out_user" and password "secret_sauce"
    And I click the login button
    Then I should see the locked out error message
