            #=======Meltdown Mitigation=======

def is_criticality_balanced(temperature, neutrons_emitted):
    return (
    temperature < 800
        and neutrons_emitted > 500
    and temperature * neutrons_emitted < 500000
    )
    
result = is_criticality_balanced(750, 600)
print(result)

def reactor_efficiency(voltage, current, theoretical_max_power):
    
    generated_power = voltage * current
    efficiency_percentage = generated_power / theoretical_max_power * 100

    if efficiency_percentage >= 80:
        return "green"
    elif efficiency_percentage >= 60 and efficiency_percentage < 80:
        return "orange"
    elif efficiency_percentage >= 30 and efficiency_percentage < 60:
        return "red"
    else:
        return "black"
    
result = reactor_efficiency(200, 50, 15000)
print(result)

def fail_safe(temperature, neutrons_produced_per_second, threshold):
    reactor_power = temperature * neutrons_produced_per_second
    lower_limit_threshold = threshold * 90 / 100
    upper_limit = threshold * 110 / 100
    if reactor_power < lower_limit_threshold:
        return "LOW"
    elif reactor_power >= lower_limit_threshold and reactor_power <= upper_limit:
        return "NORMAL"
    else:
        return "DANGER"
    
result = fail_safe(1000, 30, 5000)
print(result)


