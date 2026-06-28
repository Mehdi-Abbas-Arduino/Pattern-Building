# 5*5 grid square grid 

for i in range(1,6):
    for j in range(1,6):
        print('*',end=' ')
    print()
    
# Right Angle 
for i in range(1,5):
    for j in range(i):
        print('*',end=' ')
    print()
    
# decreasing Angle
for i in range(5,1,-1):
    for j in range(i):
        print('*',end=' ')
    print()
    

n = 5

for i in range(n):
    
    for j in range(i,n):
        print(' ',end=' ')
        
    for j in range(i+1):
        print('*',end=' ')
    print()
n = 5
for i in range(n):
    for j in range(i+1):
        print(' ',end=' ')
    for j in range(i,n):
        print('*',end=' ')
           
    print()