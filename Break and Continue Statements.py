#Break Statement is used to terminate the loop statement and 
# transfer execution to the statement immediately following the loop.
#Continue Statement is used to skip the current iteration of the loop and 
# continue with the next iteration of the loop.
i=1
while i<=10:
    print(i,end=" ")
    if i==5:
        break
    i+=1
print("\n")

i=1
while(i<=20):
    if i==5:
        i+=1
        continue
    print(i,end=" ")
    i+=1