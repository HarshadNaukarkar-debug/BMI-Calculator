def calculate_bmi(weight, height):
    return weight / (height ** 2)

def get_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal weight"
    elif bmi < 30:
        return "Overweight"
    elif bmi < 35:
        return "Obese Class I"
    else:
        return "Obese Class II+"

def get_ideal_weight(height):
    low  = round(18.5 * height ** 2, 1)
    high = round(24.9 * height ** 2, 1)
    return low, high

def get_tip(category):
    tips = {
        "Underweight":    "Tip: Consider a nutritious, calorie-rich diet. Consult a doctor.",
        "Normal weight":  "Tip: Great job! Maintain your balanced diet and regular exercise.",
        "Overweight":     "Tip: Try moderate exercise and reduce processed food intake.",
        "Obese Class I":  "Tip: Consult a healthcare provider for a weight management plan.",
        "Obese Class II+":"Tip: Please seek medical advice for personalised guidance.",
    }
    return tips.get(category, "")

def get_float_input(prompt, min_val, max_val):
    while True:
        try:
            value = float(input(prompt))
            if not (min_val <= value <= max_val):
                print(f"  Error: Value must be between {min_val} and {max_val}. Try again.")
            else:
                return value
        except ValueError:
            print("  Error: Please enter a numeric value (e.g. 70 or 1.75). Try again.")

def main():
    print("=" * 40)
    print("       BMI CALCULATOR")
    print("=" * 40)

    name = input("Enter your name (or press Enter to skip): ").strip()
    name = name if name else "User"

    print()
    weight = get_float_input("Enter your weight in kg   (e.g. 70):   ", 10, 500)
    height = get_float_input("Enter your height in m    (e.g. 1.75): ", 0.5, 3.0)

    bmi      = calculate_bmi(weight, height)
    category = get_category(bmi)
    low, high = get_ideal_weight(height)
    tip      = get_tip(category)

    print()
    print("=" * 40)
    print(f"  Result for: {name}")
    print("-" * 40)
    print(f"  BMI Value    : {bmi:.2f}")
    print(f"  Category     : {category}")
    print(f"  Ideal range  : {low} kg  to  {high} kg")
    print("-" * 40)
    print(f"  {tip}")
    print("=" * 40)

    # Ask if they want to check again
    again = input("\nCalculate again? (yes / no): ").strip().lower()
    if again in ("yes", "y"):
        print()
        main()
    else:
        print("\nStay healthy! Goodbye.")

if __name__ == "__main__":
    main()