
# Vì sao transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu?
# => Vì nó có tính bất biến không làm thay đổi trực tiếp

# Chuỗi giao dịch thực tế được phân tách bằng ký tự nào?
#=> phân tách bằng '|' 

# Vì sao transaction.split("-") là sai?
# => vì nó phân tách bằng kí tự '|' không phải '-'

# Sau khi tách bằng sai delimiter, dữ liệu trong parts bị lệch như thế nào?
# dữ liệu bị lệnh nghiêm trọng, vd: parts[0] = 'Nguyen Van A | Python'

# Vì sao cần .strip() lại từng phần sau khi split()?
# => vì khi strip chưa tách thì nó chỉ xóa dấu cách ở đầu với cuối đoạn string chưa bị chưa tách 
 
# Vì sao cần chuyển amount từ chuỗi sang số trước khi định dạng tiền?
# vì nếu không ép qua int thì nó sẽ không nhận dạng được và không định dạnh tiền được 

transaction = " nguyEN vAn a | PYTHON-01 | 15000000 | paid "

parts = transaction.split("|")

student_name = parts[0].title().strip()
course_code = parts [1].strip().upper()
amount = int(parts [2])
status = parts[3].upper().strip()

print("Học viên:", student_name)
print("Khóa học:", course_code)
print(f"Số tiên: {amount:,} VND")
print("Trạng thái:", status)

# yêu cầu mong muốn 
# Học viên: Nguyen Van A
# Khóa học: PYTHON-01
# Số tiền: 15,000,000 VND
# Trạng thái: PAID
