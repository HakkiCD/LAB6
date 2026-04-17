from data_package import remove_duplicates, strip_whitespaces, calculate_mean, find_maximum, find_minimum

try:
    raw_input = input("Enter a comma-separated list of numbers ( 12, 5, 12, 8 , 21): ")
    string_list = raw_input.split(",")
    string_list = strip_whitespaces(string_list)
    num_list = [float(x) for x in string_list]
    num_list = remove_duplicates(num_list)

    print(f"\nCleaned and unique data: {num_list}")
    print("--------------------")
    print(f"Mean: {calculate_mean(num_list):.2f}")
    print(f"Maximum: {find_maximum(num_list)}")
    print(f"Minimum: {find_minimum(num_list)}")

except ValueError:
    print("Data Error: Please make sure you only enter numbers separated by commas.")