class student:
    @classmethod
    def getcrs(cls):
        cls.crs="python"
    def readstud(self,objinfo):  #instance method1
        print("enter {} information".format(objinfo))
        self.num=int(input("\tenter student number:"))
        self.name=input("\tenter student name:")
        self.mark=float(input("\tenter student marks:"))
        self.disstud(objinfo)

    def disstud(self,objinfo):
        student.getcrs()  #class level method
        print("{} information".format(objinfo))
        print("\tenter student number:{}".format(self.num))
        print("\tenter student name:{}".format(self.name))
        print("\tenter student marks:{}".format(self.mark))
        print("\tenter student course:{}".format(student.crs))


#main program
s1=student()
s2=student()
#read the instance data of s1 object
s1.readstud("first student")