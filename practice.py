for i in range(6):
    for j in range(i):
        print('*',end='')
    print()
    
for i in range(6,0,-1):
    for j in range(i):
        print('*',end='')
    print()
    
print()
for i in range(5):
    
        print(" "*(5-i) + "*"*(i))
    
for i in range(5,0,-1):
    
        print(" "*(5-i) + "*"*(i))
print()
for i in range(15):
    
        print(" "*(15-i) + "*"*(2*i+1))
print()       
for i in range(15,-1,-1):
    
        print(" "*(15-i) + "*"*(2*i+1))
print()
for i in range(15):
    
        print(" "*(15-i) + "*"*(2*i+1))   
for i in range(15,-1,-1):
    
        print(" "*(15-i) + "*"*(2*i+1))
print()       
for i in range(1,17):
    print('*'*i + " "*((16-i)*2)+'*'*i)