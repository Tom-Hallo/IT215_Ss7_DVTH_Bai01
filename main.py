from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# =======================
# PHẦN 1
# Phân tích:
# Input: order_id
# Output:
# - Thành công: payment_status, method
# - Thất bại: 404 nếu không tìm thấy, 500 nếu lỗi hệ thống
#
# Giải pháp 1:
# - Lưu List, duyệt từng phần tử.
# - Đơn giản nhưng tìm kiếm chậm O(n).
#
# Giải pháp 2:
# - Lưu Dict, tra cứu theo key.
# - Tìm kiếm nhanh O(1), phù hợp dữ liệu lớn.
# =======================

orders = {
    1: {"id": 1, "code": "SP001", "payment_status": "PAID", "method": "BANK_TRANSFER"},
    2: {"id": 2, "code": "SP002", "payment_status": "UNPAID", "method": "NONE"}
}

# =======================
# PHẦN 2
#
# Tiêu chí         List          Dict
# Tìm kiếm         O(n)          O(1)
# Bộ nhớ           Ít hơn        Nhiều hơn
# Dễ hiểu          Cao           Cao
# Bảo trì          Trung bình    Tốt
# Phù hợp          Ít dữ liệu    Dữ liệu lớn
#
# Chọn: Dict vì tốc độ tra cứu nhanh.
# =======================

class Publicinformation(BaseModel):
    payment_status: str
    method: str

@app.get("/orders/{order_id}/payment" , response_model=Publicinformation)
def get_payment(order_id: int):
    try:
        order = orders.get(order_id)
        if order is None:
            raise HTTPException(status_code=404, detail="Order not found")
        return order

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(status_code=500, detail="Internal server error")