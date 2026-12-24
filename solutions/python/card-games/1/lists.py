def get_rounds(round_number):
    current_round_number = round_number
    second_round = current_round_number + 1
    third_round = current_round_number + 2
    round_numbers = [current_round_number, second_round, third_round]

    return round_numbers

result = get_rounds(27)
print(result)


def concatenate_rounds(rounds_1, rounds_2):
    combined_rounds = rounds_1 + rounds_2
    return combined_rounds
result = concatenate_rounds([27, 28, 29], [35,36])
print(result)

def list_contains_round(rounds, round_number):
    return round_number in rounds

result = list_contains_round([27, 28, 29, 35, 36], 29)
print(result)

def card_average(hand):
    card_values = sum(hand)
    cards = len(hand)
    average_value_return = card_values / cards
    return average_value_return

result = card_average([5, 6, 7])
print(result)

def approx_average_is_average(hand):
    first_hand = hand[0]
    last_hand = hand[-1]
    first_and_last_average = (first_hand + last_hand) / 2
    middle_index = len(hand) // 2
    middle_card = hand[middle_index]
    actual_cards = sum(hand)
    actual_cards_length = len(hand)
    actual_average = actual_cards / actual_cards_length

    final_result = first_and_last_average == actual_average or middle_card == actual_average

    return final_result

result = approx_average_is_average([1, 2, 3, 5, 9])
print(result)

def average_even_is_average_odd(hand):
    even_cards = []
    odd_cards = []
    for index, card in enumerate(hand):
        if index % 2 == 0:
            even_cards.append(card)
        else:
            odd_cards.append(card)
    sum_of_even_cards = sum(even_cards)
    length_of_even_cards = len(even_cards)
    average_of_even_cards = sum_of_even_cards / length_of_even_cards
    sum_of_odd_cards = sum(odd_cards)
    length_of_odd_cads = len(odd_cards)
    average_of_odd_cards = sum_of_odd_cards / length_of_odd_cads

    final_result = average_of_even_cards == average_of_odd_cards

    return final_result

result = average_even_is_average_odd([2, 4, 6])
print(result)

def maybe_double_last(hand):
    last_card = hand[-1]
    if last_card == 11:
        hand[-1] = hand[-1] * 2
    return hand

hand = [5, 9, 11]
result = maybe_double_last(hand)
print(result)
