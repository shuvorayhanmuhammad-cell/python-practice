
EXPECTED_BAKE_TIME = 40


def bake_time_remaining(elapsed_bake_time):
    """Calculate the remaining baking time.

    Parameters:
        elapsed_bake_time (int): Minutes already spent baking.

    Returns:
        int: Remaining baking time in minutes.
    """
    needs_time = EXPECTED_BAKE_TIME - elapsed_bake_time
    return needs_time


def preparation_time_in_minutes(number_of_layers):
    """Calculate the preparation time for the lasagna.

    Parameters:
        number_of_layers (int): Number of lasagna layers.

    Returns:
        int: Total preparation time in minutes.
    """
    preparation_time_in_per_layer = 2
    total_time = preparation_time_in_per_layer * number_of_layers
    return total_time


def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the total elapsed cooking time.

    Parameters:
        number_of_layers (int): Number of lasagna layers.
        elapsed_bake_time (int): Minutes already spent baking.

    Returns:
        int: Total time spent preparing and baking in minutes.
    """
    preparation_time = preparation_time_in_minutes(number_of_layers)
    total_time = preparation_time + elapsed_bake_time
    return total_time
