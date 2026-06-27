# TAX_RATE = 0.20
#
# def calculate_price(price):
#     final_price = price + price * TAX_RATE
#     return final_price
# print(f"final price is: {calculate_price(200)}")

BASE_DISCOUNT = 0.05

def calculate_discount(price):
    return price - price * BASE_DISCOUNT

def calculate_discount_vip(price):
    vip_discount = 0.2
    return price - price * BASE_DISCOUNT

print(calculate_discount(1000))
print(calculate_discount_vip(1000))