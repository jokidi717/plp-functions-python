def calculate_discount(price, discount_percent):
    """
    Calculate final price after discount.
    If discount is 20% or more, apply discount.
    Otherwise, return original price.
    """
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        return price


# Prompting the user for input
price = float(input("Enter the original price of the item: "))
discount_percent = float(input("Enter the discount percentage: "))

# Calling the function
final_price = calculate_discount(price, discount_percent)

# Printing the result
print("Final Price:", final_price)
