#Dzimar Hadiyan Rashif
#552010125003

def selection_sort(data):
    n = len(data)
    count = 0

    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            count += 1
            if data[j] < data[min_index]:
                min_index = j

        data[i], data[min_index] = data[min_index], data[i]
        print(f"Iterasi {i+1}: {data}")
    return data, count

data = [42, 7, 15, 89, 23, 64, 11, 33, 50, 4, 91, 56, 28, 77, 12, 5, 39, 82, 60, 21]
hasil, langkah = selection_sort(data.copy())
print("Program selection sort")
print("Hasil:", hasil)
print("Jumlah perbandingan:", langkah)