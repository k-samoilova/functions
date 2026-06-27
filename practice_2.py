# TAX_RATE = 0.20
#
# def calculate_price(price):
#     final_price = price + price * TAX_RATE
#     return final_price
# print(f"final price is: {calculate_price(200)}")
#
# BASE_DISCOUNT = 0.05
#
# def calculate_discount(price):
#     return price - price * BASE_DISCOUNT
#
# def calculate_discount_vip(price):
#     vip_discount = 0.2
#     return price - price * BASE_DISCOUNT
#
# print(calculate_discount(1000))
# print(calculate_discount_vip(1000))

# multiply = lambda x: x * 2
#
# doubled_too = multiply(2)
# print(doubled_too)

# transactions_uah = [1200, 450, 890, 15000, 320, 50]
#
# transactions_usd = list(map(lambda t: round(t / 41.5,2), transactions_uah))
# print(transactions_usd)

raw_salaries = ["  1500", "2300 ", "  1850  ", "4000"]

clean_raw_salaries = list(map(lambda x: int(x), raw_salaries))
print(clean_raw_salaries)