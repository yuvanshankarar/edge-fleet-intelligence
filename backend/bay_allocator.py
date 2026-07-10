bays = {
    "Bay-1": False,
    "Bay-2": False,
    "Bay-3": False
}

def allocate_vehicle():

    for bay in bays:

        if not bays[bay]:
            bays[bay] = True
            return bay

    return "WAITING"