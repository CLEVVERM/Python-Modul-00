def helper_print(amount_of_days, num):

    if (amount_of_days <= num):
        print("Day ", amount_of_days)
        helper_print(amount_of_days + 1, num)
    else:
        print("Harvest time!")


def ft_count_harvest_recursive():

    a = int(input("Days until harvest: "))
    helper_print(1, a)


ft_count_harvest_recursive()
