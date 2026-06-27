# def calculate_expr(x):
#     result = x ** 2 + 2
#     return result
#
# a = calculate_expr(3)
# print(a)

def calculate_profit(rev, costs):
    if costs > rev:
        return rev - costs

    return (rev - costs) - (rev - costs) * 0.18

revenue = 500000
fixed_cost = 350000

net_profit = calculate_profit(revenue, fixed_cost)