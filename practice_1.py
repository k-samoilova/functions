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

# def converter(amount, r, fee_percent = 0):
#     total_suma = amount * r
#     fee = total_suma * fee_percent
#     return total_suma - fee
#
# suma = 1000
# rate = 45
#
# print(f"ur money is {converter(suma, rate, 0.03)}")
#
# def bonus(suma_prodajiv,stavka_bonysy,minim_harant_bonus = 1500):
#     total = suma_prodajiv * stavka_bonysy
#     if total < minim_harant_bonus:
#         return minim_harant_bonus
#     else:
#         return total
#
# manager1 = bonus(50000,0.05)
# manager2 = bonus(10000,0.05, 3000)
#
# print(f"first sum of bonus: {manager1}")
# print(f"second sum of bonus: {manager2}")
#
# def analyze_branches(target,*args):
#     total_revenue = sum(args)
#     successesful_stores = 0
#     for store in args:
#         if store > target:
#             successesful_stores += 1
#     print(f"ur total revenue: {total_revenue}")
#     print(f"ur successesful stores: {successesful_stores}")
# analyze_branches(50000,42000,53000)
# print(suma,count)

def premia(income, *args):
    total = 0
    for x in args:
        if x < 10000:
            total = 0;
        elif 10000 < x < 50000:
            total += x * 0.05
        else:
            total += x * 0.1

    return total

premia(5000, 12000, 60000, 8000)
print(f"Premium: {premia}")
