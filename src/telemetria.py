import random

def coletar():
    return {
        "temperatura": random.randint(20, 100),
        "energia": random.randint(10, 100),
        "buffer": random.randint(0, 100),
        "geolocalizacao": random.randint(85, 100)
    }