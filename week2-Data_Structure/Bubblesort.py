def bubblesort(numbers):
    size=len(numbers)
    for i in range(size-1):
        for j in range(size-i-1):
            if numbers[j]>numbers[j+1]:
                temp=numbers[j]
                numbers[j]=numbers[j+1]
                numbers[j+1]=temp

    return numbers

if __name__ == '__main__':
    elements = [5,9,2,1,67,34,88,34]
    print(f"Before sorting: {elements}")
    sorted_elements = bubblesort(elements)
    print(f"After sorting: {sorted_elements}")  