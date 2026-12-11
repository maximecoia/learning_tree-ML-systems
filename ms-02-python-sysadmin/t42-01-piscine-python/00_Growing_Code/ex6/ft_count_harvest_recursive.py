def ft_count_harvest_recursive() -> None:
    days: int = int(input("Days until harvest: "))

    def count_from(day: int) -> None:
        if day > days:
            return
        print(f"Day {day}")
        count_from(day + 1)

    count_from(1)
    print("Harvest time!")
