def shopping_cart() -> str | float :
    """calculates the final cost of a purchase"""
    name = input("What is your name?")
    product_name = input("What did you get?")
    price= float(input("What is the price?"))
    quantity = int(input("How many did you get?"))
    discount = float(input("What is your discount (0 - 1)?"))
    sales_tax = 0.10
    subtotal - price * quantity
    total_tax = (price * quantity)* sales_tax
    your_cost = total_tax * price + quantity

    if 0 <= discount <= .5 : 
        discount_amount = total_tax + your_cost * discount
        print(f"Customer: {name}")
        print(f"Product: {product_name}")
        return your_cost - discount_amount
    else:
        return 'discount must between 0 and 1 for rounding purposes'
print(shopping_cart())
