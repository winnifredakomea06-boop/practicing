def shopping_cart() -> str | float :
    """calculates the final cost of a purchase"""
    name = input("What is your name?")
    product_name = input("What did you get?")
    price= float(input("What is the price?"))
    quantity = int(input("How many did you get?"))
    discount = float(input("What is your discount (0 - 0.5)?"))
    sales_tax = 0.10
    subtotal = price * quantity

    if 0 <= discount <= .5 :
        discount_amount = subtotal * discount
        discounted_price = subtotal - discount_amount
        total_tax = subtotal * sales_tax
        your_cost = discounted_price + total_tax

        print(f"Customer: {name}")
        print(f"Product: {product_name}")
        print(f"Item Cost: {subtotal}")
        print(f"Sales Tax: {round(total_tax), 2}")
        print(f"Total: {round(your_cost,2)}")
        print("Have a nice day!")
    
    else:
        return 'discount must between 0 and 0.5 for rounding purposes'

shopping_cart()