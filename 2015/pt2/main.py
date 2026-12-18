up = "("
down = ")"
floor = 0

file = open("input.txt", "r")
content  = file.read()
for n in content:
    if n == "(":
        floor+=1
    elif n == ")":
        floor -= 1

    if floor == -1:
        print("FOUND IT: " + str(content.index(n)))
        break

print(floor)

file.close()