age = int(input("Nhập tuổi: "));
systolic_blood_pressure = int(input("Huyết áp tâm thu (mmHg): "));

if not (age < 75):
    print("Tuổi quá cao!");
elif not (systolic_blood_pressure >= 90 and systolic_blood_pressure <= 140):
    print("Lỗi! Huyết áp tâm thu quá cao hoặc nhập sai dữ liệu");
else: 
    print("Bệnh nhân đã đủ điều kiện mổ");

# age: Kiểu số nguyên (int), đại diện cho tuổi bệnh nhân.
# systolic_blood_pressure: Kiểu số nguyên (int), đại diện cho huyết áp tâm thu.

# dùng chỉ 1 điều kiện nếu sai chỉ in ra lỗi luôn thì tự xem lí do như nào
# bệnh viện cần nhanh chóng nên không quan tâm chỉ cần sai điều kiện cần thì không được ngay