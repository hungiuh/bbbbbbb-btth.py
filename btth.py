name = input('nhập tên')
birth = int(input('nhập năm sinh'))
day_sick = int(input('ngày bệnh'))
temp = int(input('nhiệt độ cơ thể'))
monney = int(input('chi phí khám'))

if not (name):
    print('Tên lỗi')
else:
    print('Tên bệnh nhân ', name)

if (birth > 1900 and birth <= 2026):
    print('Tuổi: ', 2026 - birth)
else:
    print('Tuổi L')

if (day_sick > 0):
    print('Số ngày bệnh', day_sick)
else:
    print('Ngày lỗi')

if (temp < 45 and temp >= 30):
    print('nhiệt độ cơ thể: ', temp)
else:
    print('Nhiệt độ lỗi')

if (monney > 0):
    print('Tổng phí khám', monney*1.1)
else:
    print('Chi phí lỗi')

if (temp < 45 and temp >= 38 and day_sick >= 3):
    print('Bệnh Nguy Hiểm')
    if((2026 - birth) >= 60):
        print('Cấp cứu')
    else:
        print("Ưu tiên cao")
elif(temp < 45 and temp >= 38):
    print('Sốt cao')

elif(temp < 37.5 and temp >= 45):
    print('Sốt nhẹ')
else:
    print('Bình thường')

expense ="Chi phí cao" if monney >= 500000 else "chi phí thấp"
print(expense)