def add_me_to_the_queue(express_queue, normal_queue, ticket_type, person_name):
    if ticket_type == 1:
        express_queue.append(person_name)
    elif ticket_type == 0:
        normal_queue.append(person_name)

    return express_queue if ticket_type == 1 else normal_queue

result = add_me_to_the_queue(express_queue= ["Tony", "Bruce"], normal_queue= ["RobotGuy", "WW"], ticket_type= 0, person_name= "HawkEye")
print(result)

def find_my_friend(queue, friend_name):
    return queue.index(friend_name)


result = find_my_friend (queue=["Natasha", "Steve", "T'challa", "Wanda", "Rocket"], friend_name="Steve")
print(result)

def add_me_with_my_friends(queue, index, person_name):
    queue.insert(index, person_name)
    return queue
result = add_me_with_my_friends(queue= ["Natasha", "Steve", "T'challa", "Wanda", "Rocket"], index= 1, person_name= "Bucky")
print(result)

def remove_the_mean_person(queue, person_name):
    queue.remove(person_name)
    return queue

result = remove_the_mean_person(queue = ["Natasha", "Steve", "Eltran", "Wanda", "Rocket"], person_name= "Eltran")
print(result)

def how_many_namefellows(queue, person_name):
    return queue.count(person_name)

result = how_many_namefellows(queue= ["Natasha", "Steve", "Eltran", "Natasha", "Rocket"], person_name="Natasha")
print(result)

def remove_the_last_person(queue):
    return queue.pop()

result = remove_the_last_person(queue=["Natasha", "Steve", "Eltran", "Natasha", "Rocket"])
print(result)


def sorted_names(queue):
    return sorted(queue)

result = sorted_names(queue=["Natasha", "Steve", "Eltran", "Natasha", "Rocket"])
print(result)
