try:
    x = float(input("Оң сан енгізіңіз: "))
    if x <= 0:
        raise ValueError("Сан теріс немесе нөлге тең! Оң сан енгізіңіз.")
    print("Сіз енгізген сан:", x)
except ValueError as ve:
    print("Қате:", ve)
