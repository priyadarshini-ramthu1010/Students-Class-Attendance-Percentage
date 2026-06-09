class StudentAttendance:
    def __init__(self, present, absent):
        self.present = present
        self.absent = absent

    def calculate_attendance(self):
        total = self.present + self.absent
        percentage = (self.present / total) * 100

        print("Present Students:", self.present)
        print("Absent Students:", self.absent)
        print("Total Students:", total)
        print("Attendance Percentage:", percentage, "%")

if __name__ == "__main__":
    present = int(input("Enter number of present students: "))
    absent = int(input("Enter number of absent students: "))
    attendance = StudentAttendance(present, absent)
    attendance.calculate_attendance()