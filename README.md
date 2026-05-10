# Financial Capital Budgeting Calculator

## Project Overview
This is an interactive Python-based tool designed to assist in capital budgeting decisions. Unlike a basic calculator, this script applies core financial theories to provide actionable investment advice. It evaluates project profitability and explicitly tells the user whether to **Accept or Reject** a project based on standard financial decision rules. A key highlight of this project is that it is built using pure Python logic without relying on external libraries like NumPy or Pandas, demonstrating a strong grasp of financial formulas and algorithmic implementation.

## Key Features
The calculator provides comprehensive analysis using the following financial metrics:
* **Net Present Value (NPV):** Applies the NPV rule to determine if a project adds value.
* **Internal Rate of Return (IRR):** Compares the IRR against a user-defined hurdle rate to provide an investment decision.
* **Profitability Index (PI):** Evaluates the benefit-cost ratio to suggest project acceptance.
* **Payback Period:** Calculates the time required to recover the initial investment.

## Technical Implementation
* **Decision Logic:** The script integrates conditional statements that apply financial theory (e.g., if NPV > 0 then "Project is profitable").
* **Binary Search Algorithm:** The `calculate_irr` function utilizes a binary search technique to find the IRR with high precision.
* **Interactive CLI:** Features a user-friendly command-line menu for easy navigation between different financial calculations.
* **Data Formatting:** Results are formatted to two decimal places for professional financial reporting.

## How to Use
1. Ensure you have Python installed on your system.
2. Run the `Financial Calculator.py` script.
3. Follow the terminal prompts to enter your investment amount, project duration, and annual cash flows.
4. Select the desired metric (1-5) from the menu to see the theoretical recommendation.
