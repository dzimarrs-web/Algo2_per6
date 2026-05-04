#Dzimar Hadiyan Rashif
#552010125003

def bubble_sort(data):
    n = len(data)
    count = 0

    for i in range(n):
        for j in range(0, n - i - 1):
            count += 1
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
        print(f"Iterasi {i+1}: {data}")
    return data, count

data = [42, 7, 15, 89, 23, 64, 11, 33, 50, 4, 91, 56, 28, 77, 12, 5, 39, 82, 60, 21]
hasil, langkah = bubble_sort(data.copy())
print("Program bubble sort")
print("Hasil:", hasil)
print("Jumlah perbandingan:", langkah)