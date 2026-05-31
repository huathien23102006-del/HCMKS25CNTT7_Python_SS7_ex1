# 1 Vì sao student_name.strip() không làm thay đổi trực tiếp biến student_name?
# 2 Vì sao student_name.title() không tạo ra kết quả "Nguyen Van A" trong chương trình hiện tại?
# 3 Vì sao student_code.upper() không làm mã học viên chuyển thành chữ hoa?
# 4 Vì sao email.lower() không làm email chuyển thành chữ thường?
# 5 Muốn các phương thức xử lý chuỗi có hiệu lực, cần làm gì?

# vì .strip() chỉ trả về chuỗi mới đã xóa khoảng trắng, nhưng chưa gán lại vào biến.
# vì .title() tạo chuỗi mới nhưng chương trình không lưu lại kết quả.
# vì .upper() không sửa chuỗi gốc, chỉ trả về bản chữ hoa mới.
# vì .lower() cũng chỉ tạo chuỗi mới chứ không cập nhật biến ban đầu.
# Cần gán lại kết quả cho biến.

student_name = " nguYen vAn a "
student_code = " rk-001-python"
email = " student01@gmail.com "

student_name = student_name.strip()
student_name = student_name.title()

student_code = student_code.strip()
student_code = student_code.upper()

email = email.strip()
email = email.lower()

print("Họ tên: ", student_name)
print("Mã học viên: ",student_code)
print("Email: ", email)