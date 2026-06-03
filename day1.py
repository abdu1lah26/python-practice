def calculate_stats(number):
    mean = sum(number) / len(number)
    maximum = max(number)
    minimum = min(number)
    return mean, maximum, minimum

marks = [85, 92, 78, 95, 60, 88, 100]
mean, maximum, minimum = calculate_stats(marks)

print("Mean", mean)
print("Maximum", maximum)
print("Minimum", minimum)

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)    

    def grade(self):
        avg = self.average()
        
        if avg >= 85:
            return "A"
        elif avg >= 70:
            return "B"
        else: 
            return "C"
        
    def is_topper(self):
        return self.average() > 90
        
s1 = Student("Abdullah", [85, 92, 78, 95, 88])
s2 = Student("Aaditya", [90, 90, 90, 90, 99])
print(s1.name, "got grade", s1.grade(), s1.is_topper())
print(s2.name, "got grade", s2.grade(), s2.is_topper())

student_info = {
    "name": "Abdullah",
    "age": 19,
    "college": "MMMUT",
    "branch": "CSE"
}

for key, value in student_info.items():
    print(f"{key}: {value}")