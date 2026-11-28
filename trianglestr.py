#HELLOO
#I JUST WANTED TO GET THIS KINDA PATTERN WHEN I ENTER A STR
#FOR EXAMPLE: STR=laya
#l 
#l a 
#l a y 
#l a y a

#(TRY WRITING IT ON A PAPER ND WRITE THE INDEX NUMS TRYNA FIND THE LOGIC)
#with indexes it looks something like:

#0 1 2 3
#l : : :
#l a : :
#l a y :
#l a y a

#REST FIGURE IT OUT YOURSELF :) (Before reading the code)

s = input("enter ")
for i in range(len(s)):
    for j in range(i+1):
        print(s[j],end=" ")
    print()


