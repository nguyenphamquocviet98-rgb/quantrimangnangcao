# ĐỀ THI TRẮC NGHIỆM TỔNG HỢP - QUẢN TRỊ MẠNG NÂNG CAO
> **Tổng số câu hỏi: 100 câu** | **4 Chương + Buổi 5** | **3 mức độ: Nhận biết – Thông hiểu – Vận dụng**  
> **Hướng dẫn:** Khoanh/ghi đáp án (A, B, C hoặc D). Đáp án & giải thích chi tiết ở cuối file.

---

# CHƯƠNG 1: TỔNG QUAN MẠNG MÁY TÍNH & TỰ ĐỘNG HÓA MẠNG (25 câu)

---

**Câu 1.** Trong mạng truyền thống (Traditional Networks), các thiết bị mạng hoạt động dựa trên phương thức nào?  
A. Cấu hình tập trung thông qua phần mềm điều khiển (Controller)  
B. Cấu hình thủ công từng thiết bị (Box-by-Box configuration) thông qua giao diện dòng lệnh (CLI)  
C. Tự động hóa hoàn toàn bằng Python và Ansible  
D. Đồng bộ hóa trực tiếp qua điện toán đám mây  

**Câu 2.** Mặt phẳng dữ liệu (Data Plane / Forwarding Plane) trong thiết bị mạng thường được xử lý bằng gì để đạt tốc độ cao?  
A. Phần cứng chuyên dụng (ASIC)  
B. Các script Python chạy trên hệ điều hành Linux  
C. Giao diện dòng lệnh CLI thủ công  
D. Bộ điều khiển SDN tập trung trên Cloud  

**Câu 3.** Mạng lai (Hybrid Network) có chức năng chính là gì?  
A. Kết nối an toàn giữa hệ thống tại chỗ (On-Premises) và hệ thống trên Cloud thông qua các kênh chuyên dụng  
B. Thay thế hoàn toàn hệ thống mạng LAN truyền thống bằng mạng không dây  
C. Quản lý tên miền và cấp phát địa chỉ IP tự động cho thiết bị đầu cuối  
D. Tách biệt mặt phẳng quản lý và mặt phẳng bảo mật  

**Câu 4.** Hệ thống dịch vụ nào đóng vai trò quản lý và theo dõi không gian địa chỉ IP toàn doanh nghiệp trong môi trường quy mô lớn?  
A. DNS & DHCP  
B. IPAM (IP Address Management)  
C. CDN (Content Delivery Network)  
D. SNMP & Syslog  

**Câu 5.** Mục đích chính của việc sử dụng mạng phân phối nội dung (CDN) trong doanh nghiệp là gì?  
A. Cấp phát địa chỉ IP tự động cho thiết bị đầu cuối  
B. Tăng tốc độ truy cập dữ liệu cho các chi nhánh ở xa  
C. Quản lý phân giải tên miền nội bộ  
D. Tăng cường bảo mật theo mô hình Zero Trust  

**Câu 6.** Dịch vụ nào chịu trách nhiệm phân phối lưu lượng truy cập đến các máy chủ ứng dụng nhằm tránh quá tải và đảm bảo tính sẵn sàng cao?  
A. Load Balancing  
B. IPAM  
C. DHCP  
D. Syslog  

**Câu 7.** Chỉ số Throughput trong mạng máy tính được định nghĩa là gì?  
A. Dung lượng đường truyền tối đa trên lý thuyết  
B. Lưu lượng dữ liệu thực tế được truyền tải thành công qua mạng trong một khoảng thời gian  
C. Thời gian để một gói tin di chuyển từ nguồn đến đích  
D. Tỷ lệ phần trăm gói tin bị thất lạc trên đường truyền  

**Câu 8.** Chỉ số nào rất quan trọng đối với các ứng dụng thời gian thực như VoIP hoặc Video Conference?  
A. Bandwidth (Băng thông lý thuyết)  
B. Latency (Độ trễ) và Jitter (Biến động độ trễ)  
C. IPAM management  
D. Số lượng thiết bị kết nối qua CLI  

**Câu 9.** Giao thức nào chuyên dùng để theo dõi trạng thái, tài nguyên CPU/RAM và lưu lượng của thiết bị mạng?  
A. SNMP  
B. DHCP  
C. DNS  
D. BGP  

**Câu 10.** Nguyên tắc cốt lõi của mô hình bảo mật Zero Trust là gì?  
A. Mặc định tin tưởng hoàn toàn các thiết bị bên trong mạng nội bộ  
B. "Không bao giờ tin tưởng, luôn luôn xác thực" đối với mọi truy cập  
C. Chỉ bảo vệ khu vực biên giới mạng (Firewall vành đai)  
D. Tự động hóa toàn bộ cấu hình bằng Python  

**Câu 11.** Công cụ hoặc ngôn ngữ nào thường được sử dụng trong tự động hóa mạng (Network Automation) để giảm thiểu sai sót do con người?  
A. Grafana và ELK Stack  
B. Python, Ansible và Netconf/YANG  
C. SNMP và NetFlow  
D. DNS và DHCP  

**Câu 12.** Các công cụ nào thường được dùng để xây dựng bảng điều khiển (Dashboard) trực quan theo dõi tình trạng hoạt động mạng thời gian thực?  
A. Python và Ansible  
B. Grafana hoặc ELK Stack  
C. IPsec VPN và SSL VPN  
D. OSPF và BGP  

**Câu 13.** Khái niệm NetDevOps trong quản trị mạng hiện đại được hiểu là gì?  
A. Thay thế hoàn toàn hệ điều hành mạng bằng Linux Ubuntu  
B. Mở rộng các nguyên lý, văn hóa và công cụ DevOps (Git, CI/CD, Tự động hóa) vào lĩnh vực quản trị hạ tầng mạng  
C. Chỉ sử dụng duy nhất ngôn ngữ Java để lập trình thiết bị mạng  
D. Loại bỏ hoàn toàn vai trò kỹ sư mạng trong doanh nghiệp  

**Câu 14.** Điểm yếu lớn nhất của mạng truyền thống khi cần thay đổi chính sách bảo mật hoặc cấu hình toàn mạng là gì?  
A. Quá trình cấu hình phải thực hiện thủ công trên từng thiết bị, tốn thời gian và dễ xảy ra sai sót cấu hình (Human Error)  
B. Tốc độ truyền tải dữ liệu luôn chậm hơn 10 lần so với mạng SDN  
C. Không thể kết nối được với các hệ thống điện toán đám mây  
D. Yêu cầu toàn bộ thiết bị mạng phải chạy hệ điều hành Linux  

**Câu 15.** Định dạng dữ liệu JSON sử dụng các ký tự nào để biểu diễn Object (Đối tượng) và Array (Mảng)?  
A. Ngoặc tròn () cho Object, ngoặc nhọn {} cho Array  
B. Ngoặc nhọn {} cho Object, ngoặc vuông [] cho Array  
C. Ngoặc vuông [] cho Object, ngoặc nhọn {} cho Array  
D. Dấu nháy đơn '' cho Object, dấu nháy kép "" cho Array  

**Câu 16.** Định dạng YAML sử dụng cơ chế nào để phân cấp dữ liệu?  
A. Dấu ngoặc nhọn {} và ngoặc vuông []  
B. Thụt lùi khoảng trắng (Indentation)  
C. Các thẻ đóng mở như HTML  
D. Dấu chấm phẩy (;) kết thúc mỗi dòng  

**Câu 17.** Trong mô hình tự động hóa mạng tiêu chuẩn, công thức sinh cấu hình CLI hoàn chỉnh là gì?  
A. Cấu hình CLI = File CSV + Regex  
B. Cấu hình CLI = Jinja2 Template + Dữ liệu biến (YAML/JSON)  
C. Cấu hình CLI = HTML + CSS  
D. Cấu hình CLI = SQL Query + Database  

**Câu 18.** Thư viện Netmiko trong Python có đặc điểm gì nổi bật?  
A. Là thư viện xử lý hình ảnh và video  
B. Dựa trên nền tảng Paramiko, chuyên quản lý kết nối SSH đến thiết bị mạng, hỗ trợ hơn 100 hệ điều hành khác nhau  
C. Chỉ hỗ trợ duy nhất thiết bị của hãng Cisco  
D. Là công cụ xây dựng giao diện web cho router  

**Câu 19.** Thư viện NAPALM có ưu điểm cốt lõi gì so với Netmiko?  
A. NAPALM không cần kết nối SSH để giao tiếp với thiết bị  
B. NAPALM cung cấp lớp trừu tượng hóa đa hãng (Multi-vendor), chuẩn hóa dữ liệu trả về dạng JSON/Dictionary thống nhất và hỗ trợ cơ chế Commit/Rollback  
C. NAPALM chỉ hỗ trợ thiết bị Juniper  
D. NAPALM có tốc độ kết nối nhanh hơn Netmiko 100 lần  

**Câu 20.** Framework Nornir có đặc điểm kỹ thuật nào làm nó vượt trội trong các kịch bản tự động hóa quy mô lớn?  
A. Nornir viết bằng ngôn ngữ Go, chạy trên Docker container  
B. Nornir là Automation Framework thuần Python, hỗ trợ xử lý đa luồng (Multithreading) với tốc độ cực nhanh  
C. Nornir là phần mềm đồ họa GUI không cần viết code  
D. Nornir chỉ hỗ trợ giao thức Telnet  

**Câu 21.** Ansible hoạt động theo cơ chế nào khi tương tác với các thiết bị mạng đích?  
A. Yêu cầu cài đặt agent (phần mềm đại lý) trên mỗi thiết bị đích  
B. Agentless — Không cần cài phần mềm đại lý lên thiết bị đích, tương tác hoàn toàn qua SSH hoặc REST API  
C. Yêu cầu thiết bị đích phải chạy hệ điều hành Windows Server  
D. Chỉ có thể giao tiếp qua giao thức Telnet không mã hóa  

**Câu 22.** Các kênh truyền dữ liệu bảo mật nào thường được sử dụng cho nhân viên làm việc từ xa (Remote Access)?  
A. HTTP và FTP  
B. IPsec VPN hoặc SSL/TLS VPN  
C. SNMP và NetFlow  
D. Direct Connect và Site-to-Site VPN  

**Câu 23.** Mặt phẳng điều khiển (Control Plane) trong thiết bị mạng đảm nhiệm chức năng chính nào?  
A. Chuyển tiếp gói tin ở tốc độ dây (wire-speed)  
B. Chạy các giao thức định tuyến, xây dựng bảng định tuyến, đưa ra quyết định điều khiển luồng dữ liệu  
C. Cung cấp giao diện web cho người dùng cuối  
D. Mã hóa toàn bộ dữ liệu truyền qua đường truyền vật lý  

**Câu 24.** Mục tiêu hàng đầu của tự động hóa mạng (Network Automation) là gì?  
A. Loại bỏ hoàn toàn vai trò của kỹ sư mạng  
B. Giảm thiểu sai sót con người (Human Error), rút ngắn thời gian triển khai và chuẩn hóa cấu hình đồng bộ  
C. Tăng giá thành triển khai hệ thống mạng  
D. Buộc tất cả nhân viên phải học lập trình C++  

**Câu 25.** Module mạng cisco.ios trong Ansible có những thành phần chính nào?  
A. ios_image (quản lý hình ảnh), ios_gui (giao diện đồ họa)  
B. ios_command (Gửi lệnh show), ios_config (Đẩy lệnh cấu hình), ios_l2_interfaces (Quản lý cổng L2)  
C. ios_reboot (khởi động lại), ios_delete (xóa cấu hình)  
D. ios_web (quản lý web), ios_email (gửi email cảnh báo)  

---

# CHƯƠNG 2: PHÂN TÍCH CÁC MÔ HÌNH MẠNG & KIẾN TRÚC SDN (25 câu)

---

**Câu 26.** Mô hình OSI gồm bao nhiêu tầng?  
A. 4 tầng  
B. 5 tầng  
C. 7 tầng  
D. 8 tầng  

**Câu 27.** Tầng nào của mô hình OSI chịu trách nhiệm định tuyến gói tin và sử dụng địa chỉ IP?  
A. Tầng 2 – Data Link  
B. Tầng 3 – Network  
C. Tầng 4 – Transport  
D. Tầng 5 – Session  

**Câu 28.** Giao thức nào sau đây thuộc tầng Giao vận (Transport Layer)?  
A. Ethernet  
B. IP  
C. TCP  
D. HTTP  

**Câu 29.** Chức năng chính của tầng Liên kết dữ liệu (Data Link Layer) là gì?  
A. Định tuyến giữa các mạng khác nhau  
B. Quản lý địa chỉ MAC và đóng gói dữ liệu thành frame  
C. Quản lý phiên giao tiếp giữa các ứng dụng  
D. Truyền bit qua môi trường vật lý  

**Câu 30.** Mô hình TCP/IP thường được mô tả gồm bao nhiêu tầng?  
A. 3 tầng  
B. 4 tầng  
C. 5 tầng  
D. 7 tầng  

**Câu 31.** Trong mô hình TCP/IP, tầng Application tương ứng gần nhất với các tầng nào của mô hình OSI?  
A. Tầng 1 và 2  
B. Tầng 2 và 3  
C. Tầng 4 và 5  
D. Tầng 5, 6 và 7  

**Câu 32.** Thiết bị nào sau đây hoạt động chủ yếu ở tầng 2 của mô hình OSI?  
A. Router  
B. Hub  
C. Switch Layer 2  
D. Repeater  

**Câu 33.** Router thực hiện chức năng chính nào sau đây?  
A. Khuếch đại tín hiệu điện/quang  
B. Chuyển tiếp frame dựa trên địa chỉ MAC trong cùng LAN  
C. Định tuyến gói tin dựa trên địa chỉ IP giữa các mạng  
D. Chỉ xử lý dữ liệu ở tầng ứng dụng  

**Câu 34.** Thiết bị nào sau đây có khả năng phân tích sâu nội dung lưu lượng và hỗ trợ các chức năng ở tầng cao hơn?  
A. Hub  
B. Repeater  
C. Bridge  
D. Next-Generation Firewall  

**Câu 35.** Điểm khác biệt cốt lõi nhất giữa kiến trúc mạng truyền thống và mạng SDN là gì?  
A. SDN sử dụng cáp quang tốc độ cao thay vì cáp đồng  
B. SDN tách rời mặt phẳng điều khiển (Control Plane) ra khỏi mặt phẳng dữ liệu (Data Plane)  
C. SDN loại bỏ hoàn toàn các thiết bị định tuyến (Router) trong hệ thống  
D. Mạng truyền thống sử dụng phần mềm còn SDN chỉ sử dụng phần cứng thuần túy  

**Câu 36.** Trong kiến trúc 3 lớp của SDN, giao diện kết nối giữa Lớp ứng dụng và Lớp điều khiển được gọi là gì?  
A. Southbound API  
B. Northbound API  
C. OpenFlow Protocol  
D. Data Plane Interface  

**Câu 37.** Giao thức OpenFlow đóng vai trò chủ đạo ở thành phần nào của kiến trúc SDN?  
A. Lớp ứng dụng (Application Layer)  
B. Lớp điều khiển (Control Layer)  
C. Giao diện hướng nam (Southbound API)  
D. Giao diện hướng bắc (Northbound API)  

**Câu 38.** Thành phần nào bên trong một OpenFlow Switch chịu trách nhiệm lưu trữ các dòng quy tắc (Flow Entries)?  
A. Secure Channel  
B. Control Plane Module  
C. Flow Table (Bảng luồng)  
D. Routing Table  

**Câu 39.** Đâu là SDN Controller mã nguồn mở được phát triển hoàn toàn bằng ngôn ngữ Python?  
A. OpenDaylight (ODL)  
B. ONOS  
C. Ryu Controller  
D. Cisco ACI  

**Câu 40.** Trong kiến trúc 3 tầng của SDN, tầng nào chịu trách nhiệm chạy các thuật toán định tuyến và quản lý trạng thái mạng toàn cục?  
A. Tầng hạ tầng (Infrastructure Layer)  
B. Tầng ứng dụng (Application Layer)  
C. Tầng điều khiển (Control Layer)  
D. Tầng vật lý (Physical Layer)  

**Câu 41.** Tầng ứng dụng (Application Layer) trong SDN bao gồm các thành phần nào?  
A. Các bo mạch vi mạch chuyên dụng ASIC và linh kiện phần cứng định tuyến  
B. Các cáp quang và cổng kết nối vật lý giữa các Switch  
C. Các chương trình phần mềm, ứng dụng dịch vụ (như cân bằng tải, tường lửa) tương tác với Controller qua Northbound API  
D. Các cơ sở dữ liệu lưu trữ log hệ thống  

**Câu 42.** Lợi ích cốt lõi của việc tách biệt Control Plane ra khỏi Data Plane trong mạng SDN là gì?  
A. Giúp thiết bị mạng tiêu thụ ít điện năng hơn  
B. Cho phép quản trị mạng tập trung, linh hoạt, dễ dàng tự động hóa và tối ưu hóa tài nguyên mạng từ một điểm duy nhất  
C. Loại bỏ hoàn toàn sự cần thiết của các kỹ sư mạng  
D. Giảm dung lượng cáp mạng cần sử dụng trong trung tâm dữ liệu  

**Câu 43.** Mô hình chức năng quản trị mạng FCAPS bao gồm những thành phần nào?  
A. Firewall, Configuration, Access, Protocol, Security  
B. Fault, Configuration, Accounting, Performance, Security  
C. Forwarding, Control, Application, Physical, Session  
D. File, Cloud, API, Python, SSH  

**Câu 44.** Cơ chế hoạt động của OpenFlow Switch khi nhận một gói tin mới diễn ra theo trình tự nào?  
A. Gói tin đến → Xóa Flow Table → Khởi động lại Switch  
B. Gói tin đến → Tra cứu Flow Table → Nếu khớp thì thực thi action; Nếu không khớp thì gửi Packet-In lên Controller  
C. Gói tin đến → Gửi ngay ra tất cả cổng → Không cần kiểm tra luật  
D. Gói tin đến → Mã hóa bằng WPA3 → Chuyển tiếp  

**Câu 45.** ONOS được thiết kế chuyên biệt cho phân khúc nào?  
A. Các dự án sinh viên và phòng thí nghiệm nhỏ  
B. Nhà mạng viễn thông (Carrier-grade) và trung tâm dữ liệu quy mô lớn  
C. Các thiết bị IoT gia đình thông minh  
D. Quản lý mạng Wi-Fi quán cà phê  

**Câu 46.** OpenDaylight (ODL) được phát triển bằng ngôn ngữ lập trình nào và dưới sự bảo trợ của tổ chức nào?  
A. Python, tổ chức Apache Foundation  
B. Java, tổ chức Linux Foundation  
C. C++, tổ chức IEEE  
D. Go, tổ chức IETF  

**Câu 47.** Trong chuẩn IEEE 802.1X, thành phần nào đóng vai trò Authenticator (cửa ngõ kiểm soát truy cập)?  
A. Máy trạm của người dùng (Supplicant)  
B. Máy chủ cơ sở dữ liệu RADIUS  
C. Thiết bị chuyển mạch Switch hoặc Access Point không dây  
D. Tường lửa biên (Perimeter Firewall)  

**Câu 48.** Mô hình kiến trúc quản trị mạng nào cho phép một NMS trung tâm duy nhất quản lý toàn bộ thiết bị?  
A. Mô hình phân tán (Distributed)  
B. Mô hình tập trung (Centralized)  
C. Mô hình ngang hàng (Peer-to-Peer)  
D. Mô hình mắt lưới (Mesh)  

**Câu 49.** Kênh bảo mật (Secure Channel) giữa OpenFlow Switch và SDN Controller sử dụng cổng TCP chuẩn nào?  
A. TCP 80 và 443  
B. TCP 22 và 830  
C. TCP 6653 (và phiên bản cũ 6633)  
D. TCP 161 và 162  

**Câu 50.** Hạn chế lớn nhất của mạng truyền thống mà SDN ra đời để khắc phục là gì?  
A. Thiếu cáp quang tốc độ cao  
B. Tính khép kín và độc quyền của nhà sản xuất (Vendor Lock-in), cấu hình thủ công phân tán, thiếu góc nhìn toàn cục  
C. Không hỗ trợ giao thức TCP/IP  
D. Không có khả năng truyền dữ liệu qua sóng vô tuyến  

---

# CHƯƠNG 3: AN NINH MẠNG KHÔNG DÂY (25 câu)

---

**Câu 51.** Chuẩn IEEE 802.11 ban đầu được công bố với tốc độ truyền dữ liệu tối đa khoảng bao nhiêu?  
A. 2 Mbps  
B. 11 Mbps  
C. 54 Mbps  
D. 600 Mbps  

**Câu 52.** Đặc điểm nào sau đây đúng với chuẩn IEEE 802.11b?  
A. Hoạt động chủ yếu ở băng tần 5 GHz, tốc độ 54 Mbps  
B. Hoạt động ở băng tần 2,4 GHz, tốc độ tối đa khoảng 11 Mbps  
C. Hoạt động ở băng tần 6 GHz, tốc độ nhiều Gbps  
D. Là chuẩn đầu tiên hỗ trợ OFDMA  

**Câu 53.** Điểm khác biệt chính giữa IEEE 802.11a và IEEE 802.11g là gì?  
A. 802.11a dùng 5 GHz, còn 802.11g dùng 2,4 GHz  
B. 802.11a dùng 2,4 GHz, còn 802.11g dùng 5 GHz  
C. Cả hai đều chỉ hoạt động ở 6 GHz  
D. 802.11a không hỗ trợ tốc độ 54 Mbps  

**Câu 54.** Sự tương ứng nào sau đây giữa chuẩn IEEE 802.11 và thế hệ Wi-Fi là đúng?  
A. 802.11n → Wi-Fi 4; 802.11ac → Wi-Fi 5; 802.11ax → Wi-Fi 6  
B. 802.11n → Wi-Fi 5; 802.11ac → Wi-Fi 6; 802.11ax → Wi-Fi 7  
C. 802.11g → Wi-Fi 4; 802.11n → Wi-Fi 5; 802.11ac → Wi-Fi 6  
D. 802.11ac → Wi-Fi 4; 802.11ax → Wi-Fi 5; 802.11be → Wi-Fi 6  

**Câu 55.** Wi-Fi 6E khác Wi-Fi 6 chủ yếu ở điểm nào?  
A. Chỉ hoạt động ở băng tần 2,4 GHz  
B. Bổ sung khả năng hoạt động trên băng tần 6 GHz  
C. Thay thế hoàn toàn chuẩn 802.11ax bằng 802.11b  
D. Chỉ hỗ trợ tốc độ tối đa 11 Mbps  

**Câu 56.** Chuẩn nào gắn với Wi-Fi 7?  
A. IEEE 802.11n  
B. IEEE 802.11ac  
C. IEEE 802.11ax  
D. IEEE 802.11be  

**Câu 57.** Trong mạng Wi-Fi sử dụng CSMA/CA, khi thiết bị muốn truyền dữ liệu nhưng kênh đang bận, thiết bị thường sẽ làm gì?  
A. Truyền ngay để chiếm kênh  
B. Chờ cho kênh rảnh rồi thực hiện cơ chế backoff trước khi truyền  
C. Ngắt kết nối khỏi Access Point  
D. Chuyển sang sử dụng WEP  

**Câu 58.** NAV (Network Allocation Vector) trong Wi-Fi có chức năng chính nào?  
A. Mã hóa dữ liệu bằng AES  
B. Xác định địa chỉ IP của thiết bị  
C. Cung cấp cơ chế cảm nhận kênh ảo, cho biết khoảng thời gian kênh được dự kiến sử dụng  
D. Tạo mật khẩu WPA3  

**Câu 59.** Phát biểu nào sau đây đúng về WEP và WPA2?  
A. WEP an toàn hơn WPA2 vì sử dụng khóa dài hơn  
B. WEP là giao thức bảo mật hiện đại được khuyến nghị cho Wi-Fi hiện nay  
C. WPA2 sử dụng AES-CCMP và an toàn hơn đáng kể so với WEP  
D. WPA2 không hỗ trợ mã hóa dữ liệu  

**Câu 60.** Đặc điểm nổi bật của WPA3-Personal so với WPA2-Personal là gì?  
A. Sử dụng WEP thay cho AES  
B. Sử dụng SAE, giúp tăng khả năng chống tấn công đoán mật khẩu offline  
C. Không cần xác thực người dùng  
D. Không sử dụng cơ chế mã hóa dữ liệu  

**Câu 61.** Lỗ hổng KRACK (Key Reinstallation Attack) khai thác điểm yếu nào trong WPA2?  
A. Mã hóa RC4 quá ngắn  
B. Bắt tay 4 bước (4-Way Handshake) bị cài lại khóa phiên khi nhận lại thông điệp 3  
C. Mật khẩu người dùng quá đơn giản  
D. Giao thức DNS bị giả mạo  

**Câu 62.** Trong mô hình xác thực IEEE 802.1X, ba thực thể tham gia bao gồm những gì?  
A. Client, Access Point, Firewall  
B. Supplicant, Authenticator, Authentication Server  
C. User, Gateway, RADIUS Server  
D. Client, Switch, Web Server  

**Câu 63.** Phương thức xác thực EAP nào được đánh giá là có độ bảo mật cao nhất do yêu cầu chứng chỉ số ở cả hai chiều Client và Server?  
A. EAP-MD5  
B. PEAP  
C. EAP-TLS  
D. EAP-TTLS  

**Câu 64.** Cơ chế hoạt động của giao thức PEAP (Protected EAP) là gì?  
A. Yêu cầu chứng chỉ số cài đặt trên thiết bị Client trước khi khởi tạo kết nối  
B. Tạo một đường hầm mã hóa TLS trước, sau đó xác thực người dùng bằng mật khẩu bên trong đường hầm đó  
C. Tự động mã hóa lưu lượng bằng khóa đối xứng mà không cần máy chủ xác thực  
D. Truyền mật khẩu dưới dạng văn bản rõ (plain text) qua sóng không dây  

**Câu 65.** Việc tự động sinh khóa phiên riêng biệt (Dynamic TKIP/AES Keys) cho từng Client mang lại lợi ích gì?  
A. Giúp tăng tốc độ truyền dữ liệu của Access Point lên gấp đôi  
B. Ngăn chặn việc giải mã chéo gói tin giữa các thiết bị trong cùng một mạng không dây  
C. Loại bỏ hoàn toàn nhu cầu sử dụng mật khẩu đăng nhập  
D. Cho phép các thiết bị IoT tự động kết nối mà không cần cấu hình  

**Câu 66.** Nguyên lý hoạt động cơ bản của cơ chế Client Isolation (AP Isolation) là gì?  
A. Chặn hoàn toàn lưu lượng đi ra Internet của các thiết bị khách  
B. Chặn mọi gói tin giao tiếp trực tiếp ở Layer-2 giữa các Client kết nối cùng một AP  
C. Tự động ngắt kết nối các thiết bị có dấu hiệu nhiễm mã độc  
D. Giới hạn băng thông truyền tải của từng Client xuống mức tối thiểu  

**Câu 67.** Giải pháp bắt buộc nào để bảo vệ mạng nội bộ khỏi nguy cơ từ thiết bị IoT hoặc khách vãng lai?  
A. Tắt tính năng phát SSID của mạng nội bộ  
B. Ánh xạ SSID khách vào các VLAN độc lập bị giới hạn truy cập về mạng lõi  
C. Sử dụng chung một mật khẩu WPA2-Enterprise cho cả nhân viên và khách  
D. Cấu hình gán địa chỉ IP tĩnh cho toàn bộ thiết bị khách  

**Câu 68.** Điểm cải tiến quan trọng nhất của Wi-Fi Enhanced Open (OWE) so với mạng Open truyền thống là gì?  
A. Yêu cầu người dùng phải nhập mật khẩu phức tạp trước khi truy cập  
B. Bắt buộc người dùng phải xác thực qua máy chủ RADIUS  
C. Tự động mã hóa lưu lượng vô tuyến giữa Client và AP mà không cần nhập mật khẩu  
D. Giới hạn mỗi AP chỉ cho phép tối đa 10 thiết bị kết nối đồng thời  

**Câu 69.** Hình thức tấn công "Evil Twin" trong mạng không dây được thực hiện bằng cách nào?  
A. Làm tràn ngập các gói tin Deauthentication để ngắt kết nối của mọi thiết bị  
B. Bức tử sóng vô tuyến bằng cách phát tín hiệu nhiễu trên cùng tần số  
C. Giả mạo một Access Point hợp lệ (cùng SSID, MAC) để dụ người dùng kết nối vào và đánh cắp thông tin  
D. Dò quét vị trí địa lý của AP để tìm điểm yếu vật lý  

**Câu 70.** Loại tấn công nào gửi liên tục các khung quản lý giả mạo để cưỡng ép ngắt kết nối nạn nhân?  
A. Deauth Flood Attack  
B. Wardriving  
C. Karma Attack  
D. Man-in-the-Middle Attack  

**Câu 71.** Hoạt động "Wardriving" trong bảo mật mạng không dây được hiểu là gì?  
A. Đánh cắp thiết bị Access Point vật lý từ văn phòng công ty  
B. Bàn giao quyền quản trị AP cho một thiết bị không rõ nguồn gốc  
C. Di chuyển xung quanh các khu vực để tìm kiếm, thu thập thông tin và bản đồ hóa các mạng Wi-Fi yếu  
D. Tấn công chiếm quyền điều khiển trực tiếp router thông qua cổng WAN  

**Câu 72.** Chuẩn IEEE 802.11w (PMF) giải quyết vấn đề gì?  
A. Tăng tốc độ truyền dữ liệu lên gấp đôi  
B. Mã hóa và bảo vệ các khung quản lý (Deauthentication, Disassociation) khỏi bị giả mạo  
C. Thay thế giao thức WPA2 bằng WEP  
D. Cung cấp thêm băng tần 6 GHz cho Wi-Fi  

**Câu 73.** WPA3-Enterprise sử dụng chế độ bảo mật nào ở mức cao nhất?  
A. RC4 với IV 24-bit  
B. 192-bit Suite B (AES-256-GCM, SHA-384)  
C. DES 56-bit  
D. MD5 128-bit  

**Câu 74.** Hệ thống WIPS (Wireless Intrusion Prevention System) hoạt động bằng cách nào?  
A. Sử dụng AP chuyên biệt quét phổ tần 24/7 để phát hiện AP giả mạo (Rogue AP) và tự động vô hiệu hóa  
B. Chỉ gửi email cảnh báo cho quản trị viên mà không có hành động tự động  
C. Tắt toàn bộ mạng Wi-Fi khi phát hiện mối đe dọa  
D. Yêu cầu tất cả người dùng phải đổi mật khẩu hàng ngày  

**Câu 75.** Biện pháp "cứng hóa thiết bị AP" (Hardening) bao gồm những hành động nào?  
A. Tăng công suất phát sóng lên tối đa và mở rộng phạm vi phủ sóng  
B. Vô hiệu hóa giao thức quản trị cũ (HTTP, Telnet, SNMPv1/v2), bắt buộc dùng HTTPS/SSHv2/SNMPv3 và cập nhật firmware thường xuyên  
C. Giảm số lượng ăng-ten phát sóng xuống còn 1  
D. Chuyển toàn bộ AP sang chế độ bridge không quản lý  

---

# CHƯƠNG 4: TỰ ĐỘNG HÓA QUẢN TRỊ SDN VỚI PYTHON (20 câu)

---

**Câu 76.** Trong Network Automation, cấu trúc dữ liệu nào thích hợp nhất để lưu trữ cấu hình dạng key-value?  
A. List  
B. Dictionary  
C. Tuple  
D. Set  

**Câu 77.** Mục đích chính của khối lệnh try-except trong xử lý ngoại lệ mạng là gì?  
A. Tăng tốc độ truyền tải dữ liệu giữa các thiết bị mạng  
B. Tự động sửa lỗi cấu hình sai trên router/switch  
C. Bắt các lỗi kết nối (Timeout, Authentication Error...) giúp script không bị crash đột ngột  
D. Mật mã hóa toàn bộ dữ liệu gửi qua giao thức SSH  

**Câu 78.** Phương thức HTTP nào được sử dụng để đẩy một Flow Rule mới lên SDN Controller?  
A. POST  
B. GET  
C. PUT  
D. DELETE  

**Câu 79.** Hàm nào trong Python giúp chuyển đổi chuỗi JSON thành Python Dictionary hoặc List?  
A. json.dumps()  
B. json.loads()  
C. json.stringify()  
D. json.parse()  

**Câu 80.** Trong bối cảnh Mạng lai, điểm khác biệt quan trọng giữa thiết bị SDN hiện đại và thiết bị truyền thống là gì?  
A. Thiết bị truyền thống chỉ hỗ trợ REST API, thiết bị SDN chỉ hỗ trợ SSH  
B. Thiết bị SDN hiện đại hỗ trợ REST API/NETCONF, còn thiết bị truyền thống chủ yếu CLI qua SSH  
C. Thiết bị truyền thống không thể kết nối vào mạng LAN  
D. Thiết bị SDN không yêu cầu địa chỉ IP để quản lý  

**Câu 81.** Netmiko có ưu điểm gì so với Paramiko khi làm việc với thiết bị mạng?  
A. Netmiko là thư viện của ngôn ngữ C++  
B. Netmiko chỉ hoạt động với SDN Controller  
C. Netmiko tối ưu riêng cho thiết bị mạng (Cisco, Juniper...), tự động xử lý phân trang và nhận diện thiết bị  
D. Netmiko không sử dụng giao thức SSH  

**Câu 82.** Phương thức xác thực API nào yêu cầu gửi Credentials lấy Access Token rồi dùng Token cho các request tiếp theo?  
A. Basic Authentication  
B. Digest Authentication  
C. Token-based Authentication  
D. Multi-Factor Authentication  

**Câu 83.** Trong Flow Entry chuẩn, thành phần nào quyết định hành động xử lý gói tin (Forward, Drop, gửi về Controller)?  
A. Match Fields  
B. Priority  
C. Instructions / Actions  
D. Flow Stats  

**Câu 84.** Sử dụng DELETE để gỡ bỏ Flow Rule đem lại lợi ích quan trọng nào cho Switch?  
A. Tự động mã hóa dữ liệu truyền qua Switch  
B. Giải phóng tài nguyên phần cứng (bộ nhớ Flow Table) và ép gói tin tìm đường mới hoặc gửi về Controller  
C. Tăng tốc độ phần cứng của cổng giao tiếp  
D. Chuyển Switch từ OpenFlow sang chế độ CLI truyền thống  

**Câu 85.** Thông số rx_bytes và tx_bytes trong Port Statistics thể hiện điều gì?  
A. Số gói tin bị hủy khi nhận và truyền  
B. Tổng số gói tin bị lỗi trên đường truyền  
C. Tổng lưu lượng dữ liệu (bytes) được nhận (rx) và truyền (tx) qua cổng  
D. Địa chỉ MAC của thiết bị nhận và truyền dữ liệu  

**Câu 86.** Giao thức NETCONF (RFC 6241) hoạt động trên cổng TCP mặc định nào?  
A. Cổng TCP 80, giao thức HTTP  
B. Cổng TCP 830, giao thức SSH  
C. Cổng TCP 443, giao thức HTTPS  
D. Cổng UDP 161, giao thức SNMP  

**Câu 87.** Ngôn ngữ mô hình hóa dữ liệu YANG có đặc điểm gì?  
A. Là ngôn ngữ lập trình thay thế Python  
B. Biểu diễn cấu hình mạng dưới dạng cây phân cấp, độc lập với nhà sản xuất thiết bị  
C. Chỉ hoạt động trên thiết bị Cisco  
D. Sử dụng định dạng CSV để lưu trữ dữ liệu  

**Câu 88.** Thư viện ncclient trong Python có chức năng chính là gì?  
A. Tạo giao diện web cho bảng điều khiển mạng  
B. Thư viện Python mã nguồn mở tiêu chuẩn để tương tác với thiết bị mạng qua giao thức NETCONF  
C. Phân tích file Excel chứa danh sách thiết bị mạng  
D. Tạo đồ thị thống kê lưu lượng mạng  

**Câu 89.** Quy trình tự động hóa backup cấu hình thiết bị mạng bao gồm các bước nào?  
A. Tắt thiết bị → Tháo ổ cứng → Copy file → Bật lại thiết bị  
B. Lên lịch (Scheduling) → Kết nối & Trích xuất (Connect & Fetch running-config) → Lưu trữ & Versioning  
C. Gọi điện cho nhà cung cấp → Chờ bản backup gửi qua email  
D. Chụp ảnh màn hình cấu hình → Lưu vào USB  

**Câu 90.** "Closed-Loop Automation" (Vòng đời xử lý sự cố khép kín) gồm các giai đoạn nào?  
A. Mua thiết bị → Cài đặt → Bảo trì → Thay thế  
B. Giám sát (Monitor) → Phân tích & Phát hiện (Analyze & Detect) → Quyết định (Decide) → Hành động khắc phục (Act/Remediate)  
C. Viết code → Biên dịch → Chạy → Debug  
D. Đọc tài liệu → Thi chứng chỉ → Nhận bằng  

**Câu 91.** Lưu lượng East-West (Đông-Tây) trong Data Center hiện đại là gì?  
A. Lưu lượng từ client bên ngoài Internet vào server  
B. Lưu lượng giữa các server với nhau bên trong trung tâm dữ liệu  
C. Lưu lượng truyền qua cáp xuyên đại dương  
D. Lưu lượng backup từ server ra băng từ  

**Câu 92.** Framework PyTest được sử dụng trong kiểm thử mạng tự động để làm gì?  
A. Tạo giao diện đồ họa cho thiết bị router  
B. Viết và chạy bài kiểm tra tự động xác minh kết nối, trạng thái Flow Rule trước khi đưa vào Production  
C. Tối ưu hóa tốc độ truyền tải qua cáp đồng  
D. Quản lý giấy phép bản quyền phần mềm mạng  

**Câu 93.** Các thao tác cơ bản (NETCONF Operations) bao gồm những lệnh nào?  
A. SELECT, INSERT, UPDATE, DELETE  
B. `<get>` / `<get-config>`, `<edit-config>`, `<commit>` / `<discard-changes>`  
C. printf(), scanf(), malloc(), free()  
D. ls, cd, mkdir, rm  

**Câu 94.** Overlay Networks (VXLAN, GENEVE) trong SDN có vai trò gì?  
A. Thay thế hoàn toàn hạ tầng cáp vật lý  
B. Tạo ra các lớp mạng ảo độc lập chạy chồng lên hạ tầng mạng vật lý (Underlay)  
C. Mã hóa tất cả mật khẩu người dùng  
D. Giảm chi phí mua thiết bị Switch  

**Câu 95.** Kiến trúc cốt lõi của Ryu Controller bao gồm những thành phần chính nào?  
A. CPU, RAM, Ổ cứng, Card mạng  
B. Core & Controller (quản lý kết nối Switch), Built-in Apps, REST API (Northbound), OpenFlow (Southbound)  
C. Màn hình, Bàn phím, Chuột, Máy in  
D. HTML, CSS, JavaScript, Database  

---

# BUỔI 5: VPN & GIAO THỨC IPSEC (5 câu)

---

**Câu 96.** VPN truyền thống hoạt động dựa trên những nguyên lý bảo mật cơ bản nào?  
A. Nén dữ liệu, định tuyến tĩnh và phân giải DNS  
B. Xác thực (Authentication), Mã hóa dữ liệu (Encryption), Đường hầm VPN (Tunneling), Đảm bảo toàn vẹn dữ liệu (Integrity)  
C. Chỉ cần mã hóa, không cần xác thực  
D. Sử dụng HTTP không mã hóa kết hợp với tường lửa phần cứng  

**Câu 97.** Trong bộ giao thức IPsec, Transport Mode có đặc điểm gì về cấu trúc gói tin?  
A. Bảo vệ toàn bộ gói IP gốc và thêm IP Header mới bên ngoài  
B. Giữ nguyên IP Header gốc, chỉ bảo vệ Payload của gói tin  
C. Xóa bỏ hoàn toàn địa chỉ IP nguồn và đích  
D. Chuyển đổi gói tin IP thành frame Ethernet  

**Câu 98.** Tunnel Mode trong IPsec có đặc điểm gì khác biệt so với Transport Mode?  
A. Tunnel Mode chỉ bảo vệ phần Payload và giữ nguyên IP Header gốc  
B. Tunnel Mode bảo vệ toàn bộ gói IP gốc và thêm một IP Header mới bên ngoài  
C. Tunnel Mode không sử dụng mã hóa  
D. Tunnel Mode chỉ dùng cho mạng không dây Wi-Fi  

**Câu 99.** Kịch bản triển khai nào bắt buộc phải sử dụng IPsec Tunnel Mode?  
A. Truyền dữ liệu giữa hai ứng dụng trên cùng một máy chủ  
B. Kết nối VPN Site-to-Site giữa hai Router/Firewall biên của hai văn phòng qua Internet  
C. Gửi email nội bộ trong cùng một mạng LAN  
D. Xem trang web HTTP thông thường  

**Câu 100.** Thông số rx_bytes và tx_bytes trong Port Statistics của SDN Controller thể hiện điều gì?  
A. Số lệnh CLI đã nhận và truyền trên thiết bị  
B. Tổng lưu lượng dữ liệu (bytes) được nhận (rx) và truyền (tx) qua cổng mạng  
C. Độ trễ vật lý tính bằng mili-giây khi nhận và truyền dữ liệu  
D. Địa chỉ MAC của thiết bị nhận và truyền dữ liệu  

---
---
---

# 📋 BẢNG ĐÁP ÁN & GIẢI THÍCH CHI TIẾT

---

## CHƯƠNG 1 (Câu 1–25)

| Câu | Đáp án | Giải thích ngắn gọn |
| :---: | :---: | :--- |
| **1** | **B** | Mạng truyền thống cấu hình thủ công từng thiết bị (Box-by-Box) qua CLI. |
| **2** | **A** | Data Plane dùng vi mạch chuyên dụng ASIC để chuyển tiếp gói tin ở tốc độ phần cứng. |
| **3** | **A** | Mạng lai kết nối an toàn hệ thống On-Premises và Cloud qua VPN/Direct Connect. |
| **4** | **B** | IPAM chuyên quản lý, theo dõi và hoạch định không gian địa chỉ IP toàn doanh nghiệp. |
| **5** | **B** | CDN giúp tăng tốc truy cập nội dung cho các chi nhánh ở xa nhờ bộ nhớ đệm phân tán. |
| **6** | **A** | Load Balancing phân phối lưu lượng đều ra nhiều máy chủ để tránh quá tải. |
| **7** | **B** | Throughput là lượng dữ liệu THỰC TẾ truyền thành công (khác Bandwidth lý thuyết). |
| **8** | **B** | VoIP/Video rất nhạy với Latency (trễ) và Jitter (biến động trễ), gây giật hình méo tiếng. |
| **9** | **A** | SNMP giám sát trạng thái CPU/RAM/lưu lượng thiết bị. |
| **10** | **B** | Zero Trust: "Không bao giờ tin tưởng, luôn luôn xác thực" mọi truy cập dù trong hay ngoài mạng. |
| **11** | **B** | Python, Ansible, Netconf/YANG là bộ công cụ chuẩn cho Network Automation. |
| **12** | **B** | Grafana và ELK Stack chuyên xây dựng Dashboard giám sát mạng trực quan thời gian thực. |
| **13** | **B** | NetDevOps mở rộng văn hóa DevOps (Git, CI/CD, IaC) vào quản trị hạ tầng mạng. |
| **14** | **A** | Cấu hình thủ công Box-by-Box tốn thời gian, dễ gây sai sót Human Error. |
| **15** | **B** | JSON dùng {} cho Object và [] cho Array. |
| **16** | **B** | YAML sử dụng thụt lùi khoảng trắng (Indentation) để phân cấp dữ liệu. |
| **17** | **B** | Mô hình chuẩn: Cấu hình CLI = Jinja2 Template + File biến YAML/JSON. |
| **18** | **B** | Netmiko bọc trên Paramiko, tối ưu cho 100+ hệ điều hành mạng, tự xử lý phân trang/prompt. |
| **19** | **B** | NAPALM chuẩn hóa output dạng dict/JSON cho mọi hãng và hỗ trợ commit/rollback. |
| **20** | **B** | Nornir là Pure-Python Framework chạy đa luồng (Multithreading) cực nhanh. |
| **21** | **B** | Ansible hoạt động Agentless, không cần cài agent trên thiết bị đích, dùng SSH/API. |
| **22** | **B** | Nhân viên làm việc từ xa dùng IPsec VPN hoặc SSL/TLS VPN (Remote Access). |
| **23** | **B** | Control Plane chạy giao thức định tuyến, xây dựng bảng định tuyến, điều khiển luồng. |
| **24** | **B** | Tự động hóa giảm Human Error, rút ngắn thời gian triển khai và chuẩn hóa cấu hình. |
| **25** | **B** | Module cisco.ios gồm: ios_command (show), ios_config (cấu hình), ios_l2_interfaces (L2). |

---

## CHƯƠNG 2 (Câu 26–50)

| Câu | Đáp án | Giải thích ngắn gọn |
| :---: | :---: | :--- |
| **26** | **C** | Mô hình OSI gồm 7 tầng. |
| **27** | **B** | Tầng 3 – Network chịu trách nhiệm định tuyến gói tin bằng địa chỉ IP. |
| **28** | **C** | TCP thuộc tầng Giao vận (Transport Layer – Tầng 4). |
| **29** | **B** | Tầng Data Link quản lý địa chỉ MAC và đóng gói dữ liệu thành frame. |
| **30** | **B** | Mô hình TCP/IP gồm 4 tầng: Network Access, Internet, Transport, Application. |
| **31** | **D** | Tầng Application của TCP/IP tương ứng tầng 5, 6, 7 của OSI. |
| **32** | **C** | Switch Layer 2 hoạt động ở tầng 2 (Data Link), dùng bảng MAC chuyển tiếp frame. |
| **33** | **C** | Router định tuyến gói tin dựa trên địa chỉ IP giữa các mạng (Tầng 3). |
| **34** | **D** | Next-Generation Firewall phân tích sâu nội dung lưu lượng (Deep Packet Inspection). |
| **35** | **B** | SDN tách rời Control Plane khỏi Data Plane — bản chất cốt lõi nhất. |
| **36** | **B** | Northbound API kết nối Application Layer và Control Layer của SDN. |
| **37** | **C** | OpenFlow hoạt động ở Southbound API (giữa Controller và Switch). |
| **38** | **C** | Flow Table là thành phần cốt lõi trong OpenFlow Switch, chứa các Flow Entry. |
| **39** | **C** | Ryu Controller viết 100% bằng Python, phổ biến trong nghiên cứu và học tập. |
| **40** | **C** | Tầng điều khiển chạy thuật toán định tuyến và quản lý trạng thái mạng toàn cục. |
| **41** | **C** | Tầng ứng dụng gồm các phần mềm dịch vụ tương tác Controller qua Northbound API. |
| **42** | **B** | Tách Control Plane cho phép quản trị tập trung, tự động hóa từ một điểm duy nhất. |
| **43** | **B** | FCAPS = Fault, Configuration, Accounting, Performance, Security. |
| **44** | **B** | Gói tin đến → Tra cứu Flow Table → Khớp: thực thi action; Không khớp: Packet-In. |
| **45** | **B** | ONOS thiết kế cho nhà mạng viễn thông (Carrier-grade) và Data Center lớn. |
| **46** | **B** | OpenDaylight viết bằng Java, bảo trợ bởi Linux Foundation. |
| **47** | **C** | Authenticator trong 802.1X là Switch hoặc AP – cửa ngõ kiểm soát truy cập mạng. |
| **48** | **B** | Mô hình tập trung (Centralized) dùng 1 NMS trung tâm quản lý toàn bộ. |
| **49** | **C** | Cổng chuẩn TCP 6653 (phiên bản cũ 6633) cho Secure Channel OpenFlow. |
| **50** | **B** | SDN khắc phục Vendor Lock-in, cấu hình phân tán, thiếu góc nhìn toàn cục. |

---

## CHƯƠNG 3 (Câu 51–75)

| Câu | Đáp án | Giải thích ngắn gọn |
| :---: | :---: | :--- |
| **51** | **A** | Chuẩn 802.11 gốc (1997) có tốc độ tối đa khoảng 2 Mbps. |
| **52** | **B** | 802.11b hoạt động ở 2,4 GHz với tốc độ tối đa 11 Mbps. |
| **53** | **A** | 802.11a dùng 5 GHz, 802.11g dùng 2,4 GHz; cả hai đạt 54 Mbps. |
| **54** | **A** | 802.11n = Wi-Fi 4; 802.11ac = Wi-Fi 5; 802.11ax = Wi-Fi 6. |
| **55** | **B** | Wi-Fi 6E bổ sung băng tần 6 GHz (chữ E = Extended). |
| **56** | **D** | Wi-Fi 7 gắn với chuẩn IEEE 802.11be. |
| **57** | **B** | CSMA/CA: khi kênh bận, chờ kênh rảnh rồi thực hiện backoff trước khi truyền. |
| **58** | **C** | NAV cung cấp cơ chế cảm nhận kênh ảo, cho biết thời gian kênh đang bận. |
| **59** | **C** | WPA2 dùng AES-CCMP, an toàn hơn đáng kể so với WEP (RC4 + IV 24-bit). |
| **60** | **B** | WPA3-Personal dùng SAE (Dragonfly) chống tấn công đoán mật khẩu offline. |
| **61** | **B** | KRACK khai thác lỗi cài lại khóa phiên trong bắt tay 4 bước khi nhận lại thông điệp 3. |
| **62** | **B** | 802.1X: Supplicant (Client), Authenticator (Switch/AP), Authentication Server (RADIUS). |
| **63** | **C** | EAP-TLS bảo mật cao nhất, yêu cầu chứng chỉ số CẢ HAI đầu Client và Server. |
| **64** | **B** | PEAP tạo đường hầm TLS trước, xác thực bằng mật khẩu (MS-CHAPv2) bên trong. |
| **65** | **B** | Khóa phiên riêng biệt ngăn giải mã chéo gói tin giữa các thiết bị cùng mạng Wi-Fi. |
| **66** | **B** | Client Isolation chặn giao tiếp trực tiếp Layer-2 giữa các client cùng 1 AP. |
| **67** | **B** | Ánh xạ SSID khách vào VLAN riêng biệt có ACL giới hạn truy cập mạng lõi. |
| **68** | **C** | OWE tự động mã hóa sóng mà không cần nhập mật khẩu (mã hóa cơ hội). |
| **69** | **C** | Evil Twin giả mạo AP hợp lệ (cùng SSID, MAC) dụ người dùng kết nối vào. |
| **70** | **A** | Deauth Flood Attack gửi liên tục khung quản lý giả mạo để ép ngắt kết nối. |
| **71** | **C** | Wardriving = di chuyển dò quét để bản đồ hóa các mạng Wi-Fi yếu/không bảo mật. |
| **72** | **B** | IEEE 802.11w (PMF) mã hóa bảo vệ khung quản lý (Deauth/Disassoc) khỏi giả mạo. |
| **73** | **B** | WPA3-Enterprise mức cao nhất: 192-bit Suite B (AES-256-GCM, SHA-384). |
| **74** | **A** | WIPS dùng cảm biến AP chuyên biệt quét 24/7 phát hiện và vô hiệu hóa Rogue AP. |
| **75** | **B** | Hardening AP: tắt HTTP/Telnet/SNMPv1-v2, bắt buộc HTTPS/SSHv2/SNMPv3 + cập nhật firmware. |

---

## CHƯƠNG 4 (Câu 76–95)

| Câu | Đáp án | Giải thích ngắn gọn |
| :---: | :---: | :--- |
| **76** | **B** | Dictionary (key-value) phù hợp nhất cho cấu hình JSON/YANG/NETCONF. |
| **77** | **C** | try-except bắt lỗi Timeout, Auth Error để script không crash, tiếp tục xử lý thiết bị khác. |
| **78** | **A** | POST dùng để đẩy/thêm mới Flow Rule lên SDN Controller. |
| **79** | **B** | `json.loads()` chuyển chuỗi JSON thành Python Dict/List (loads = load string). |
| **80** | **B** | Thiết bị SDN hỗ trợ REST API/NETCONF; thiết bị truyền thống chủ yếu CLI qua SSH. |
| **81** | **C** | Netmiko tối ưu cho thiết bị mạng: tự tắt phân trang, nhận diện prompt, gửi lệnh hàng loạt. |
| **82** | **C** | Token-based: gửi credentials lấy Token, dùng Token cho các request tiếp theo. |
| **83** | **C** | Instructions / Actions quyết định hành động xử lý gói tin (Forward, Drop, Controller). |
| **84** | **B** | DELETE giải phóng bộ nhớ Flow Table, ép gói tin tìm đường mới hoặc quay về Controller. |
| **85** | **C** | rx_bytes = tổng bytes nhận; tx_bytes = tổng bytes truyền qua cổng mạng. |
| **86** | **B** | NETCONF chạy trên cổng TCP 830 qua kênh bảo mật SSH. |
| **87** | **B** | YANG biểu diễn cấu hình dạng cây phân cấp, độc lập nhà sản xuất. |
| **88** | **B** | ncclient là thư viện Python chuẩn giao tiếp NETCONF qua SSH cổng 830. |
| **89** | **B** | Quy trình backup: Scheduling → Connect & Fetch → Storage & Versioning. |
| **90** | **B** | Closed-Loop: Monitor → Analyze & Detect → Decide → Act/Remediate. |
| **91** | **B** | East-West traffic = lưu lượng giữa các server bên trong Data Center. |
| **92** | **B** | PyTest viết bài kiểm tra tự động xác minh kết nối, Flow Rule trước khi lên Production. |
| **93** | **B** | NETCONF Operations: `<get>`, `<get-config>`, `<edit-config>`, `<commit>`, `<discard-changes>`. |
| **94** | **B** | Overlay Networks (VXLAN, GENEVE) tạo lớp mạng ảo chạy chồng lên mạng vật lý. |
| **95** | **B** | Ryu: Core & Controller, Built-in Apps, REST API (Northbound), OpenFlow (Southbound). |

---

## BUỔI 5 (Câu 96–100)

| Câu | Đáp án | Giải thích ngắn gọn |
| :---: | :---: | :--- |
| **96** | **B** | VPN: Xác thực, Mã hóa, Đường hầm, Toàn vẹn dữ liệu (4 trụ cột). |
| **97** | **B** | Transport Mode giữ nguyên IP Header gốc, chỉ bảo vệ Payload (Host-to-Host). |
| **98** | **B** | Tunnel Mode bọc toàn bộ gói IP gốc và thêm New IP Header (Site-to-Site). |
| **99** | **B** | VPN Site-to-Site giữa 2 Gateway biên qua Internet bắt buộc dùng Tunnel Mode. |
| **100** | **B** | rx_bytes = tổng bytes nhận; tx_bytes = tổng bytes truyền qua cổng. |

---

> **🎯 CÁCH DÙNG ĐỀ THI NÀY ĐỂ ĐẠT ĐIỂM TỐI ĐA:**  
> 1. **Lượt 1 (Thi thử):** Che phần Đáp án ở cuối file. Làm tất cả 100 câu trong 90 phút. Ghi đáp án ra giấy nháp.  
> 2. **Lượt 2 (Chấm điểm):** Mở Bảng đáp án, đối chiếu và đánh dấu các câu sai.  
> 3. **Lượt 3 (Ôn lại):** Đọc kỹ phần Giải thích của các câu sai, tra lại slide bài giảng tương ứng.  
> 4. **Lượt 4 (Luyện lại):** Làm lại chỉ những câu đã sai cho đến khi đạt 100%.
