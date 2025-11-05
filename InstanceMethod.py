#InstanceMethod.py
class student:
    def readstd(self,objinfo):
        print("enter {} information ".format(objinfo))
        self.Num=int(input("enter student number:"))
        self.name=input("enter student name:")
    def dispstd(self,objinfo):
        print("enter {} information".format(objinfo))
        self.mark=float(input("enter student mark:"))
        self.crs=input("enter student course:")
#main program
s1=student()
s2=student()
#reading s1 & s2 values
s1.readstd("first student")
s2.readstd("second student")
#display s1 & s2 values
s1.dispstd("first student")
s2.dispstd("second student")
