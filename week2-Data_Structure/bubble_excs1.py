def bubblesort(elements,key=None):
    size = len(elements)

    for i in range(size-1):
        swapped=False
        for j in range(size-i-1):
            if elements[j][key] > elements[j+1][key]:
                temp = elements[j]
                elements[j] = elements[j+1]
                elements[j+1] = temp
                swapped=True
        if not swapped:
            break

    return elements

elements = [
        { 'name': 'mona',   'transaction_amount': 1000, 'device': 'iphone-10'},
        { 'name': 'dhaval', 'transaction_amount': 400,  'device': 'google pixel'},
        { 'name': 'kathy',  'transaction_amount': 200,  'device': 'vivo'},
        { 'name': 'aamir',  'transaction_amount': 800,  'device': 'iphone-8'},
    ]
print(f"Before sorting: {elements}")
new_elements = bubblesort(elements, key='transaction_amount')
print(f"\n \nAfter sorting: {new_elements}") 
print(f"\n \nAfter sorting: {bubblesort(elements, key='name')}")