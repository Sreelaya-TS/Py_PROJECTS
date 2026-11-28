'''
This was the difficult one to figure out 
given a str it prints a star pattern for example:
str= laya

laya
a  y
y  a
ayal

draw it on paper with index nums 
something like
    0123

  0  laya  3
  1  a  y  2 
  2  y  a  1
  3  ayal  0

'''


s = input("enter the string")
l = list(s)
print(s)
j = -2
spc = " "*(len(s) - 2)
for i in range(1,len(s)- 1):
    print(l[i], end=spc)
    print(l[j])
    j += -1
print(s[::-1])


