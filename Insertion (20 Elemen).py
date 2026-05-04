#Dzimar Hadiyan Rashif
#552010125003

def insertion_sort(data):
    count = 0

    for i in range(1, len(data)):
        key = data[i]
        j = i - 1

        while j >= 0 and data[j] > key:
            count += 1
            data[j + 1] = data[j]
            j -= 1

        data[j + 1] = key
        print(f"Iterasi {i+1}: {data}")
    return data, count

data = [42, 7, 15, 89, 23, 64, 11, 33, 50, 4, 91, 56, 28, 77, 12, 5, 39, 82, 60, 21]
hasil, langkah = insertion_sort(data.copy())
print("Program insertion sort")
print("Hasil:", hasil)
print("Jumlah perbandingan:", langkah)