thepalindrome=input("enter a value:)")
for i in range(len(thepalindrome)//2):
    if thepalindrome[i] != thepalindrome[len(thepalindrome)-1-i]:
        print("it is not a palindrome")
        break
    else:
        print("it is a palindrome")