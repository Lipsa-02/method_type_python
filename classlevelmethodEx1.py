#classlevelmethodEx1.py
class student:
    @classmethod
    def getdetails(cls):
        cls.crs="python"
        cls.cnt="india"
        cls.dispdetails()
    @classmethod
    def dispdetails(cls):
        print("student course={}".format(cls.crs))
        print("sduent country={}".format(cls.cnt))
#main program
student.getdetails()