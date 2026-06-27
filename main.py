# def calculate_expr(x):
#     result = x ** 2 + 2
#     return result
#
# a = calculate_expr(3)
# print(a)

# def calculate_profit(rev, costs):
#     if costs > rev:
#         return rev - costs
#
#     return (rev - costs) - (rev - costs) * 0.18
#
# revenue = 500000
# fixed_cost = 350000
#
# net_profit = calculate_profit(revenue, fixed_cost)

# def check_credit_score(income, debt):
#     if income <= 0:
#         return "refused: not enough funds"
#     credit_load = (debt / income) * 100
#     if credit_load > 40:
#         return "refused: high credit load"
#     else:
#         return "approved"
# print(check_credit_score(40000,18000))
#
# if check_credit_score(income, debt):
#     print("can u get loan")
# else:
#     print("no")

def converter(amount, r, fee_percent = 0):
    total_suma = amount * r
    fee = total_suma * fee_percent
    return total_suma - fee

suma = 1000
rate = 45

print(f"ur money is {converter(suma, rate, 0.03)}")