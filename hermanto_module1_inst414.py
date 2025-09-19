import pandas as pd

df = pd.read_csv("student_exam_scores.csv")

hr_less = df[df["hours_studied"] < 6]
exam_less_mean = hr_less["exam_score"].mean()
hr_more = df[df["hours_studied"] >= 6]
exam_more_mean = hr_more["exam_score"].mean()

data = {
    'Hours studied': ["Less than 6 hours", "More than or equal to 6 hours"],
    'Exam score': [exam_less_mean, exam_more_mean]
}

table = pd.DataFrame(data)
print(table)
    


