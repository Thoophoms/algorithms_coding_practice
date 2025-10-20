def binary_search(arr, correct_num):
    low = 0
    high = len(arr) -1
    count_worst_case = 1
    print(f"Array length: {len(arr)}")

    while low <= high:
        print(f"\nGuesses time: {count_worst_case}")
        mid_index = (low + high) // 2
        guess_num = arr[mid_index]
        print(f"Guess number: {guess_num}")

        if guess_num == correct_num:
            return f"Correct!! it's {guess_num} in the index {mid_index}.\n"
        elif guess_num < correct_num:
            print("Too Low")
            low = mid_index + 1
        else:
            print("Too high")
            high = mid_index - 1
        count_worst_case += 1


    return None


test_1 = binary_search([1,3,5,7,9], 3)
print(test_1)

test_2 = binary_search([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18, 20, 50], 50)
print(test_2)

test_3 = binary_search(["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p"], "p")
print(test_3)

test_4 = binary_search([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36], 1)
print(test_4)