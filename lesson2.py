# phân tích 
# transaction.strip() không làm thay đổi chuỗi ban đầu vì trong python các hàm không 
# thể trực tiếp thay đổi giá trị của chuỗi gốc 
# chuỗi giao dịch thực tế được phân tách bằng dấu " | " nên dùng transaction.split("-") là sai
# sau khi tách bằng sai delimiter, dữ liệu trong parts thay vì nhận được 1 ds gồm 4 thông tin 
# cần thiết nhưng dữ liệu trong parts chỉ có 2 thông tin gây sai lệch index
# cần strip() vì khi split() sẽ để xóa khoảng trắng ở chuỗi gốc 
# cần chuyển amount từ chuỗi sang số trước khi định dạng tiền vì để thêm dấu "," để phân cách các 
# hàng giá trị tiền tệ trong python cần phải ở dạng số

# code đã sửa lại
transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "
transaction = transaction.strip()
parts = transaction.split("|")
student_name = parts[0].strip()
course_code = parts[1].strip()
amount_str = parts[2].strip()
status = parts[3].strip()
student_name = student_name.title()
course_code = course_code.upper()
amount_numeric = int(amount_str)
amount_formatted = f"{amount_numeric:,} VND"
status = status.upper()

print(f"Học viên: {student_name}")
print(f"Khóa học: {course_code}")
print(f"Số tiền: {amount_formatted}")
print(f"Trạng thái: {status}")