# day 1: 6 people, day 2: 20, day 3: 75 ======> last 3 days combined

def outbreak_tracker(days):
    
    if days <= 0:
        raise ValueError("Must be a value 1 or greater")
    
    elif days == 1:
        return 6
    elif days == 2:
        return 20
    elif days == 3:
        return 75
    
    return outbreak_tracker(days - 1) + outbreak_tracker(days - 2) + outbreak_tracker(days - 3)

d = int(input("How many days has it been?: "))

result = outbreak_tracker(d)

print(result)

