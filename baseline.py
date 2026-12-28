print("Google Cloud AI Hackathon - Week 1")

marks = [80, 75, 90, 85, 70]

print("Sample data:", marks)
print("Total:", sum(marks))
print("Average:", sum(marks) / len(marks))
print("Maximum:", max(marks))
print("Minimum:", min(marks))

for mark in marks:
    if mark >= 80:
        print(mark, "- Good")
    else:
        print(mark, "- Needs improvement")