fp_database=["a","b","c","d","e"]
#set of fingerprint data


def fpm(x): #function 1
    if x in fp_database: #if the inputted fingerprint matches one of the ones stored in database,
        print("access granted") #grant access and print "access granted"
        raise SystemExit #
    else:
        print("fingerprint doesnt match, please try again")
    return()
    
for i in range (1, 4):
    a=input("input fingerprint attempt " + str(i) + ": ")
    fpm(a)
    

def pwm(x): #function
    if pw_input==str(pw):
        print("access granted")
        raise SystemExit
    elif i<3:
        print("try again")
    return()

for i in range (1, 4):
    pw="123456"
    pw_input=str(input("input password: "))
    pwm(pw_input)
    
print("access denied")
