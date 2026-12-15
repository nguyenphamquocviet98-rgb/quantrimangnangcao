
# HỆ THỐNG KIỂM THỬ MẠNG TỰ ĐỘNG BẰNG PYATS / GENIE

## 1. Giới thiệu

Đồ án xây dựng hệ thống kiểm thử tự động hạ tầng mạng
ảo lập trên GNS3 bằng framework Cisco pyATS / Genie.

Hệ thống tự động kết nối SSH đến các router Cisco,
thực hiện kiểm thử và xuất báo cáo TXT, HTML.

## 2. Môi trường triển khai

- GNS3 trên Windows
- VMware Workstation
- Ubuntu Linux
- Python 3
- Cisco pyATS / Genie
- 3 router Cisco IOS: R1, R2, R3
- 2 máy tính VPCS: PC1, PC2
- 1 Ethernet Switch và 1 Cloud

## 3. Địa chỉ quản trị

| Thiết bị | Địa chỉ IP |
|---|---|
| Ubuntu | 192.168.172.128 |
| R1 | 192.168.172.11 |
| R2 | 192.168.172.12 |
| R3 | 192.168.172.13 |

Mạng quản trị sử dụng VMware VMnet1.

## 4. Các bài kiểm thử

1. test_network.py: Kiểm tra interface quản trị.
2. test_genie_interfaces.py: Kiểm tra interface bằng Genie.
3. test_ospf.py: Kiểm tra láng giềng OSPF.
4. test_routing.py: Kiểm tra bảng định tuyến OSPF.
5. test_ping.py: Kiểm tra khả năng liên lạc bằng Ping.

## 5. Hướng dẫn cài đặt

Yêu cầu Python tương thích với phiên bản pyATS / Genie.

Tạo môi trường ảo:

python3 -m venv .venv

Kích hoạt môi trường:

source .venv/bin/activate

Cài đặt thư viện:

python -m pip install pyats genie genie.libs.parser pyyaml

## 6. Hướng dẫn chạy

Bước 1: Khởi động mô hình GNS3.

Bước 2: Kiểm tra Ubuntu có thể kết nối SSH đến R1, R2, R3.

Bước 3: Kiểm tra thông tin trong testbed.yaml.

Bước 4: Chạy toàn bộ bài kiểm thử:

python run_all_tests.py

## 7. Kết quả đầu ra

Chương trình tự động tạo thư mục reports, bao gồm:

- Báo cáo TXT chứa log chi tiết.
- Báo cáo HTML hiển thị PASS/FAIL.
- Thống kê tổng số bài kiểm thử.
- Tỷ lệ bài kiểm thử đạt.
- Thời gian thực hiện kiểm thử.

## 8. Kịch bản thực nghiệm

TN01: Mạng bình thường, 5 PASS và 0 FAIL.

TN02: Ngắt Ethernet1/0 trên R1,
1 PASS và 4 FAIL.

TN03: Khôi phục Ethernet1/0 trên R1,
5 PASS và 0 FAIL.

## 9. Lưu ý

Đây là môi trường thử nghiệm phục vụ mục đích học tập.

Các địa chỉ IP và thông tin đăng nhập trong testbed.yaml
cần phù hợp với cấu hình GNS3.

Thiết bị Cisco IOS cũ có thể yêu cầu cấu hình tương thích
thuật toán SSH trên Ubuntu.
Không sử dụng các thuật toán SSH cũ trên mạng thực tế.

