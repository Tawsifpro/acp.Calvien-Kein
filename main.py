# #Open file and storing file in a virable
# file_r = open ("demo.txt","r")
# print(file_r.read())
# file_r.close()

# #Opening a file with writing in a virable
# file_w = open("demo.txt","w")
# file_w.write("Your football is cancel for rainy day.")
# file_w.close()

# #Opening a file in append mode
# file_a = open("demo.txt","a")
# file_a.write("I am 13 years old")
# file_a.close()

file_line = open("demo.txt","r")
counter = 0
# reading from file
lines = file_line.read()
line_list = lines.split(".")
for i in line_list:
    if i:
        counter +=1
        print(i)
print(f"This is the number of lines in the file:{counter-1}")