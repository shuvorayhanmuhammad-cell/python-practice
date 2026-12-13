def value_of_card(card):
    if card == "A":
        return 1
    elif card in ("J", "Q", "K"):
        return 10
    else:
        return int(card)
result = value_of_card("Q")


def higher_card(card_one, card_two):
    value_one = value_of_card(card_one)
    value_two = value_of_card(card_two)
    if value_one > value_two:
        return card_one
    elif value_one < value_two:
        return card_two
    else:
        return (card_one, card_two)
result = higher_card('K', '3')
print(result)


def value_of_ace(card_one, card_two):
    value_one = value_of_card(card_one)
    value_two = value_of_card(card_two)
    total_value_card = value_one + value_two
    if card_one == "A" or card_two == "A":
        return 1
    elif total_value_card + 11 > 21:
        return 1
    else:
        return 11

result = value_of_ace("6", "4")
print(result)

def is_blackjack(card_one, card_two):
    if card_one  == 'A' or card_two == 'A':
        
        if card_one in ('10', 'J', 'Q', 'K') or card_two in ('10', 'J', 'Q', 'K'):
            return True
        else:
            return False
    else:
        return False

result = is_blackjack('A', 'A')
print(result)

def can_split_pairs(card_one, card_two):
    value_one =value_of_card(card_one)
    value_two =value_of_card(card_two)
    if value_one == value_two:
        return True
    else:
        return False

result = can_split_pairs('6', '6')
print(result)

def can_double_down(card_one, card_two):
    value_one = value_of_card(card_one)
    value_two = value_of_card(card_two)
    total_value_card = value_one + value_two
    if total_value_card >= 9 and total_value_card <= 11:
        return True
    else:
        return False

result = can_double_down('4', '8')
print(result)