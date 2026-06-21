from collections import deque
stack=deque()

def reverse(string):
    for i in string:
        stack.append(i)
    reversed_string=""
    while len(stack)>0:
        reversed_string=reversed_string+""+stack.pop()
    return reversed_string
print(reverse("We will conquere COVID-19"))