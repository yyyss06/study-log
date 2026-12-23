
scores = [88, 92, 57, 75, 66, 77, 88]
def grade(score):
    if score >= 90:
        return "优秀"
    elif score >= 75:
        return "良好"
    elif score >= 60:
        return "及格"
    else:
        return "不及格"
def average(scores):
    a = 0
    b = 0
    for i in scores:
        a += i
        b += 1
    return a / b

for s in scores:
    print(f"{s} {grade(s)}")

print(f"平均分：{average(scores):.2f}")

max_score = scores[0]
for s in scores:
    if s > max_score:
        max_score = s
print(f"最高分：{max_score}")

pass_count = 0
for s in scores:
    if s >= 60:
        pass_count += 1
print(f"及格人数：{pass_count}")