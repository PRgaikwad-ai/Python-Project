month = int(input("Enter the month number(1-12): "))
year = int(input("Enter the year: "))
match month:
    case 1:
        print(f"January {year}")
    case 2:
        print(f"February {year}")
    case 3:
        print(f"March {year}")
    case 4:
        print(f"April {year}")
    case 5:
        print(f"May {year}")
    case 6:
        print(f"June {year}")
    case 7:
        print(f"July {year}")
    case 8:
        print(f"August {year}")
    case 9:
        print(f"September {year}")
    case 10:
        print(f"October {year}")
    case 11:
        print(f"November {year}")
    case 12:
        print(f"December {year}")
    case _:
        print("Invalid month number")
        exit()

match month:
    case 1|3|5|7|8|10|12:
        print(f"31 Days in month")
    case 4|6|9|11:
        print(f"30 Days in month")
    case 2:
        if ((year%4==0 and year%100 != 0) or (year%400 == 0)):
            print("29 Days in month")
        else:
            print("28 Days in month")