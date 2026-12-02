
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

  @smoke @checkout
  Scenario: Add a single product to cart
    Given I am on the SauceDemo login page
    When I enter username "standard_user" and password "secret_sauce"
    And I click the login button
    Then I should see the products page
    When I add the Sauce Labs Backpack to the cart
    Then I should see 1 item in the cart

  @regression @checkout
  Scenario: Add multiple products and verify cart details
    Given I am on the SauceDemo login page
    When I enter username "standard_user" and password "secret_sauce"
    And I click the login button
    Then I should see the products page
    When I add multiple products to the cart
    And I open the shopping cart
    Then I should see all 3 products in the cart
    And each product should have quantity 1

  @smoke @checkout
  Scenario: Complete checkout with multiple products
    Given I am on the SauceDemo login page
    When I enter username "standard_user" and password "secret_sauce"
    And I click the login button
    Then I should see the products page
    When I add multiple products to the cart
    And I open the shopping cart
    And I click the checkout button
    And I enter customer information
    And I click the continue button
    Then I should see the checkout overview with 3 products
    When I finish the order
    Then I should see the order confirmation message

  @regression @checkout
  Scenario: Sort products by price from low to high
    Given I am on the SauceDemo login page
    When I enter username "standard_user" and password "secret_sauce"
    And I click the login button
    Then I should see the products page
    When I sort products by price from low to high
    Then products should be displayed in ascending price order

  @regression @login
  Scenario: Logout from the application
    Given I am on the SauceDemo login page
    When I enter username "standard_user" and password "secret_sauce"
    And I click the login button
    Then I should see the products page
    When I click the logout button
    Then I should see the login page