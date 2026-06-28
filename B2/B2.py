"""
1. Endpoint hiện tại trong source code là:
GET /student

2. Khi gọi GET /students bị lỗi 404 Not Found vì trong chương trình không tồn tại endpoint /students. FastAPI chỉ khai báo endpoint /student nên mọi yêu cầu đến /students sẽ không được tìm thấy.

3. Tên endpoint /student chưa phù hợp vì endpoint này biểu diễn một sinh viên (số ít), trong khi yêu cầu nghiệp vụ là lấy danh sách tất cả sinh viên. Theo chuẩn RESTful, endpoint lấy danh sách nên sử dụng danh từ số nhiều là /students.

4. Dòng return students[0] chỉ trả về phần tử đầu tiên trong danh sách sinh viên, trong khi yêu cầu khách hàng là trả về toàn bộ danh sách sinh viên.

5. API đúng theo yêu cầu khách hàng là:
GET /students
API này phải trả về toàn bộ danh sách sinh viên.
"""

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]


@app.get("/students")
def get_students():
    return students