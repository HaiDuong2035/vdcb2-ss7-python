transaction = '   nguyEN vAn a | PYTHON-01 | 15000000 | paid   '

transaction.strip( )

parts = transaction.split("-")

student_name = parts[0].title()
course_code = parts[1]
amount = parts[2]
status = parts[3].upper()

print( "Học viên:", student_name)
print( "Khoa học:", course_code)
print( "So tiên:", amount, "VND")
print("Trạng thái:", status)

# transaction.strip() không làm thay đổi chuỗi ban đầu vì chưa gán chuỗi sau khi xử lý lại cho biến
# Chuỗi đang được phân tách bằng ký tự '|'
# Transaction.split("-") sai vì chuỗi phân tách bằng '|'
# Dữ liệu trong parts sẽ là parts[1] = '   nguyEN vAn a | PYTHON' và parts[2] = '01 | 15000000 | paid   '
# Cần strip() lại từng phần sau khi split() vì sau khi cắt chuỗi sẽ chứa các khoảng trắng giữ ký tự thường và dấu phân cách trong kết quả trả về
# Cần phải chuyển amount về số trước khi định dạng tiền để tiện cho xử lý dữ liệu (toán tử, v.v...) sau này

# Sửa code
transaction = '   nguyEN vAn a | PYTHON-01 | 15000000 | paid   '

transaction.strip( )

parts = transaction.split("|")

student_name = parts[0].title().strip()
course_code = parts[1].strip()
amount = float(parts[2].strip())
status = parts[3].upper().strip()

print( "Học viên:", student_name)
print( "Khoa học:", course_code)
print(f"So tiền: {amount:,} VND")
print("Trạng thái:", status)