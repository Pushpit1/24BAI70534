students_marks = {
    "Pushpit": [85, 92, 88],
    "Aman": [78, 82, 80],
    "Rahul": [92, 93, 94],
    "Ankit": [75, 72, 71]
}

def analyze_grades(data):
    averages = {name: sum(marks)/len(marks) for name, marks in data.items()}
    
    total_avg = sum(averages.values()) / len(averages)
    highest_name = max(averages, key=averages.get)
    
    print(f"Group Average: {total_avg:.2f}")
    print(f"Highest Scorer: {highest_name} ({averages[highest_name]:.2f})")
    print("Students above Group Average:")
    
    for name, avg in averages.items():
        if avg > total_avg:
            print(f"- {name}: {avg:.3f}")

analyze_grades(students_marks)