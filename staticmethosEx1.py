class std:
    def rdstd(self):
        self.no= input("enter student number:")
        self.name=input("enter student name:")
class emp:
    def rdemp(self):
        self.no=input("enter employee num:")
        self.name=input("enter employee name:")
class tch:
    def rdtch(self):
        self.no=input("enter teacher number:")
        self.name=input("enter teacher name:")
class hyd:
    @staticmethod     #decoerator
    def disobj(d,dinfo):
        print("object information {}".format(dinfo))
        for i ,j in d.__dict__.items():
            print("\t{}-->{}".format(i,j))
#main program
s=std()
e=emp()
t=tch()
#placing instance data in objects
s.rdstd()
e.rdemp()
t.rdtch()
#Taking one method for displaying all object of any class
hyd.disobj(s,"student")
hyd.disobj(e,"employee")
hyd.disobj(t,"teacher")