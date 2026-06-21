poem_dict={}

with open("poem.txt","r") as f:
    for line in f:
        words=line.split(" ")
        for word in words:
            word=word.strip()
            if word in poem_dict:
                poem_dict[word]=poem_dict[word]+1
            else:
                poem_dict[word]=1

print(poem_dict)