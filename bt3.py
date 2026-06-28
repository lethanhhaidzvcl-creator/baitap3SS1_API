# ============================
# Họ và tên : Lê Thanh Hải
# Mã sinh viên: N25DTCN015
# Bài tập: [ Vận dụng chuyên sâu ] Xây dựng API lấy danh sách sinh viên đang học
# ============================

from fastapi import FastAPI

app = FastAPI()

# Danh sách dữ liệu sinh viên ban đầu
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

# Định nghĩa endpoint đúng cấu trúc yêu cầu: GET /students/active
@app.get("/students/active")
def get_active_students():
    # Bước 1: Sử dụng list comprehension để lọc nhanh các sinh viên có status là "active"
    active_students = [student for student in students if student["status"] == "active"]
    
    # Bước 2: Kiểm tra bẫy dữ liệu - xử lý trường hợp không tìm thấy sinh viên nào
    if not active_students:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }
        
    # Bước 3: Trả về kết quả đúng cấu trúc mong đợi khi có dữ liệu
    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }