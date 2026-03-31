class Reverse:

    #Constructor
    def __init__(self,s):
        self.s =  s

    def string_reverse(self):
        return self.s[::-1]
    
a = input("Enter a String:")
reverse = Reverse(a)
print ("The Reversed string is = ",reverse.string_reverse())