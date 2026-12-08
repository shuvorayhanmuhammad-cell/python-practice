                # ===== Currency Exchange =====
                # 
                # 
                # Task 1
                #  
def exchange_money(budget, exchange_rate):      
    exchanged_amount = budget / exchange_rate
    return 	exchanged_amount                              

result = exchange_money(127.5, 1.20)
print(result)


                # Task 2

def get_change(budget, exchanging_value):
    remaining_money = budget - exchanging_value
    return remaining_money
result = get_change(127.5, 120)
print(result)


                # Task 3        

def get_value_of_bills(denomination, number_of_bills):
    total_value_bills = denomination * number_of_bills
    return total_value_bills
result = get_value_of_bills(5, 128)
print(result)



                #Task 4    

def get_number_of_bills(amount, denomination):
    value_bills = amount // denomination
    return value_bills
result = get_number_of_bills(127.5, 10)
print(result)



                #Task 5

def get_leftover_of_bills(amount, denomination):
    number_of_bills = amount // denomination
    total_bill_value = number_of_bills * denomination
    leftover_amount = amount - 	total_bill_value
    return leftover_amount
result = get_leftover_of_bills(127.5, 20)
print(result)


                # Task 6


def exchangeable_value(budget, exchange_rate, spread, denomination):
    spread_decimal = spread / 100
    exchange_fee = spread_decimal * exchange_rate
    actual_exchange_rate = exchange_rate + exchange_fee
    foreign_currency = budget / actual_exchange_rate
    number_of_bills = foreign_currency // denomination
    total_bill_value = number_of_bills * denomination
    return int(total_bill_value)    
result = exchangeable_value(127.5, 1.20, 10, 20)
print(result)     