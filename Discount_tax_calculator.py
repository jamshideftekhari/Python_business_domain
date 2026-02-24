# calculate the discount and tax for a given price
def calculate_discount_and_tax(price, discount_percent, tax_rate):
    discount = price * (discount_percent / 100)
    price_after_discount = price - discount
    tax = price_after_discount * (tax_rate / 100)
    final_price = price_after_discount + tax
    return discount, tax, final_price

# Example usage
if __name__ == "__main__":
    price = 100.0
    discount_percent = 20.0
    tax_rate = 8.0

    discount, tax, final_price = calculate_discount_and_tax(price, discount_percent, tax_rate)
    print(f"Original Price: ${price}")
    print(f"Discount: ${discount}")
    print(f"Tax: ${tax}")
    print(f"Final Price: ${final_price}")