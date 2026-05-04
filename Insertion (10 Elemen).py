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

data = [5, 2, 9, 1, 5, 6, 7, 1, 10, 4]
hasil, langkah = insertion_sort(data.copy())
print("Program insertion sort")
print("Hasil:", hasil)
print("Jumlah perbandingan:", langkah)