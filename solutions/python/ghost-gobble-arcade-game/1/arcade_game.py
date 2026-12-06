from unittest import result


def eat_ghost(power_pellet_active, touching_ghost):
    return power_pellet_active and touching_ghost


def score(touching_power_pellet, touching_dot):
    return touching_power_pellet or touching_dot

def lose(power_pellet_active, touching_ghost):
    return touching_ghost and not power_pellet_active

def win(all_dots_eaten, power_pellet_active, touching_ghost):
    return all_dots_eaten and not lose(power_pellet_active, touching_ghost)

