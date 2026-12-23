def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:

    a = seed_type.capitalize()
    if unit == "area" or unit == "packets" or unit == "grams":
        print(a, "seeds: ", end="")
        if unit == "area":
            print("covers ", end="")
        print(quantity, end="")
        if unit == "packets":
            print(" packets availible", end="")
        elif unit == "grams":
            print(" grams total", end="")
        elif unit == "area":
            print(" square meters", end="")
        print()
    else:
        print("Unknown unit type")
        print()


ft_seed_inventory("govno", 50, "area")
