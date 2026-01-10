class regular():
    def __init__(self, text):
        self.text = text
        print(text)
    def reverse(self):
        return self.text[::-1]


a = regular("Hello")
print(a.reverse())


        


    
