#!/usr/bin/env python3
"""
Retirement Savings Calculator
Calculates the annual contribution needed to reach a target net worth at retirement.
Assumes a 7% annual return (approximate historical average of the S&P 500, inflation-adjusted).
"""

ANNUAL_RETURN = 0.07


def calculate_annual_contribution(current_age, current_savings, retirement_age, target_net_worth):
    """
    Uses the future value formula to solve for the required annual contribution (PMT).

    FV = PV * (1+r)^n  +  PMT * [((1+r)^n - 1) / r]

    Solving for PMT:
    PMT = (FV - PV * (1+r)^n) / [((1+r)^n - 1) / r]
    """
    n = retirement_age - current_age
    r = ANNUAL_RETURN
    growth_factor = (1 + r) ** n

    future_value_of_current_savings = current_savings * growth_factor
    annuity_factor = (growth_factor - 1) / r

    required_contribution = (target_net_worth - future_value_of_current_savings) / annuity_factor
    return required_contribution


def get_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("  Please enter a non-negative number.")
                continue
            return value
        except ValueError:
            print("  Invalid input. Please enter a number.")


def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("  Please enter a positive whole number.")
                continue
            return value
        except ValueError:
            print("  Invalid input. Please enter a whole number.")


def main():
    print("=" * 45)
    print("      Retirement Savings Calculator")
    print("=" * 45)
    print(f"  Assumed annual return: {ANNUAL_RETURN:.0%} (S&P 500 historical average, inflation-adjusted)\n")

    current_age = get_positive_int("Current age: ")
    current_savings = get_positive_float("Current savings ($): ")
    
    while True:
        retirement_age = get_positive_int("Desired retirement age: ")
        if retirement_age > current_age:
            break
        print(f"  Retirement age must be greater than your current age ({current_age}).")

    target_net_worth = get_positive_float("Target net worth at retirement ($): ")

    annual_contribution = calculate_annual_contribution(
        current_age, current_savings, retirement_age, target_net_worth
    )

    years = retirement_age - current_age
    print()
    print("=" * 45)
    if annual_contribution < 0:
        print("  Good news! Your current savings alone are")
        print(f"  projected to exceed your goal. No additional")
        print(f"  contributions are needed.")
    else:
        print(f"  Years until retirement:   {years}")
        print(f"  Required annual savings:  ${annual_contribution:>12,.2f}")
        print(f"  Required monthly savings: ${annual_contribution / 12:>12,.2f}")
    print("=" * 45)


if __name__ == "__main__":
    main()
