class student:
    def __init__(self, Name, RollNo, Marks, Average):
        self.name = Name
        self.RollNo = RollNo
        self.Marks = Marks
        self.Average =Average
    def show_details(self):
        print('Name : ',  self.name)
        print('Roll No. : ',  self.RollNo)
        print('Marks : ',  self.Marks)
        print('Average : ',  self.Average)
        print("___________________________________")
std1 = student("Alice",101,[88, 76, 92],85.33)
std1.show_details()
std2 = student("Bob",103,[78, 85, 69],77.33)
std2.show_details()