'''
This was the difficult one to figure out 
given a str it prints a star pattern for example:
str= laya
   l
  a a
 y   y
a     a
 y   y
  a a
   l
DRAW THIS ON A PAGE AND MARK INDEX NUMS ND TRY FINDING THE PATTERN 
something like:
 
0--l
1-a-a
2y---y
a-----a
 y   y
  a a
   l

this can be clear if u draw it on a sheet! :)
'''
s = input("enter ")
k = 1
print(f'{" "*(len(s) - 1)}{s[0]}')
for i in range(2,len(s)+1):
    spc = " "*(len(s) - i)
    print(f'{spc}{s[i-1]}{k*" "}{s[i-1]}')
    k = k + 2

j = k - 4 #I struggled to find this but debugger was a lot of help in visualising this! 
for i in range(2,len(s)):
    spc = " "*(i-1)
    print(f'{spc}{s[len(s)-i]}{(j)*" "}{s[len(s)-i]}')
    j = j - 2
print(f'{" "*(len(s) - 1)}{s[0]}')