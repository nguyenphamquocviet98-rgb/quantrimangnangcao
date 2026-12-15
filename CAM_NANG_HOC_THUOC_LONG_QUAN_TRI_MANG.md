# CẨM NANG HỌC THUỘC LÒNG SIÊU TỐC - QUẢN TRỊ MẠNG NÂNG CAO
> **Tài liệu ôn thi cấp tốc:** Tổng hợp 50 Phản xạ 1 giây, 6 Bảng thần chú so sánh, Sổ tay con số & port mạng, 10 Bẫy trắc nghiệm kinh điển.  
> **Phạm vi kiến thức:** Bám sát toàn bộ Chuong 1, Chuong 2, Chuong 3, Chuong 4 và Chuyên đề Buổi 5.

---

## MẸO SỬ DỤNG TÀI LIỆU ĐỂ ĐẠT ĐIỂM TỐI ĐA
1. **Luyện phản xạ 1 giây (Phần 1):** Dùng tay hoặc một mẩu giấy che cột **ĐÁP ÁN / PHẢN XẠ CHỌN NGAY**, đọc dòng từ khóa ở cột bên trái và trả lời ngay trong đầu trong vòng 1-2 giây. Lặp lại 2-3 lượt trước giờ thi.
2. **Nằm lòng các Bảng đối lập (Phần 2):** Khi gặp câu hỏi so sánh (như SDN vs Traditional, EAP-TLS vs PEAP, Transport vs Tunnel Mode), lập tức dùng các đặc điểm đối chiếu để loại trừ 2-3 đáp án sai ngay lập tức.
3. **Cảnh giác bẫy thi (Phần 4):** Đọc kỹ 10 câu bẫy kinh điển để tránh rơi vào các lỗi sai câu từ của giảng viên.

---

## PHẦN 1: BẢNG 50 PHẢN XẠ 1 GIÂY (CỨ THẤY TỪ KHÓA LÀ CHỌN NGAY)

| STT | Từ khóa xuất hiện trong đề thi | ĐÁP ÁN / PHẢN XẠ CHỌN NGAY |
| :---: | :--- | :--- |
| **1** | Tách Control Plane khỏi Data Plane / Quản lý tập trung | **SDN (Software-Defined Networking)** |
| **2** | Mạng truyền thống cấu hình từng con một | **Box-by-Box qua CLI** |
| **3** | Tầng dữ liệu (Data Plane) xử lý bằng gì để đạt tốc độ cao | **Vi mạch chuyên dụng ASIC** |
| **4** | Bộ não điều khiển của toàn bộ mạng SDN | **SDN Controller (thuộc Control Layer)** |
| **5** | Giao diện kết nối giữa Lớp ứng dụng và Lớp điều khiển SDN | **Northbound API (thường là REST API)** |
| **6** | Giao diện kết nối giữa Lớp điều khiển và Thiết bị mạng SDN | **Southbound API (OpenFlow, NETCONF)** |
| **7** | Kênh Secure Channel của OpenFlow dùng cổng TCP chuẩn | **Cổng TCP 6653** (phiên bản cũ: 6633) |
| **8** | OpenFlow Switch gặp gói tin mới không khớp luật trong bảng | **Flow Table-Miss** (gửi Packet-In lên Controller hoặc Drop) |
| **9** | Một Flow Entry hoàn chỉnh gồm 3 thành phần cốt lõi | **Match Fields, Counters, Instructions / Actions** |
| **10** | SDN Controller viết 100% bằng Python, phục vụ nghiên cứu | **Ryu Controller** |
| **11** | SDN Controller viết bằng Java cho nhà mạng viễn thông (Carrier-grade) | **ONOS (Open Network Operating System)** |
| **12** | SDN Controller của Linux Foundation, đa giao thức (Enterprise) | **OpenDaylight (ODL)** |
| **13** | Quản lý và theo dõi toàn bộ không gian địa chỉ IP doanh nghiệp | **IPAM (IP Address Management)** |
| **14** | Phân phối lưu lượng tránh quá tải máy chủ | **Load Balancing (Cân bằng tải)** |
| **15** | Tăng tốc tải dữ liệu cho các chi nhánh ở xa | **CDN (Content Delivery Network)** |
| **16** | Chỉ số quyết định chất lượng dịch vụ VoIP / Video Conference | **Latency (Độ trễ) và Jitter (Biến động độ trễ)** |
| **17** | Độ sẵn sàng 5 số 9 (Five Nines) | **99.999%** (ngừng hoạt động dưới 5.26 phút/năm) |
| **18** | Giám sát trạng thái CPU/RAM và lưu lượng thiết bị mạng | **SNMP (Simple Network Management Protocol)** |
| **19** | Phân tích chi tiết dòng lưu lượng (ai dùng bao nhiêu, giao thức gì) | **NetFlow / sFlow / IPFIX** |
| **20** | Thu thập nhật ký (log) tập trung từ router, switch, firewall | **Syslog** |
| **21** | Bảng điều khiển (Dashboard) trực quan hóa mạng thời gian thực | **Grafana hoặc ELK Stack** |
| **22** | Nguyên tắc cốt lõi của Zero Trust | **"Không bao giờ tin tưởng, luôn luôn xác thực"** (Never trust, always verify) |
| **23** | Văn hóa & phương pháp đưa DevOps vào hạ tầng mạng | **NetDevOps (Infrastructure as Code - IaC)** |
| **24** | Chuyển chuỗi văn bản JSON thành Python Dict / List | `json.loads()` (có chữ 's' = load string) |
| **25** | Chuyển Python Dict / List thành chuỗi văn bản JSON | `json.dumps()` (có chữ 's' = dump string) |
| **26** | Định dạng dữ liệu cấu hình phân cấp bằng thụt lề khoảng trắng | **YAML** |
| **27** | Khuôn mẫu sinh cấu hình mạng kết hợp biến YAML/JSON | **Jinja2 Template** |
| **28** | Thư viện Python SSH tối ưu cho mạng, tự tắt ngắt trang (paging) | **Netmiko** |
| **29** | Thư viện Python trừu tượng hóa đa hãng, hỗ trợ commit & rollback | **NAPALM** (`get_facts()`, `load_merge_candidate()`, `commit_config()`) |
| **30** | Automation Framework thuần Python, chạy đa luồng siêu tốc | **Nornir** |
| **31** | Công cụ tự động hóa cấu hình tập trung dạng Agentless qua SSH | **Ansible** (chạy Playbook YAML) |
| **32** | Bắt lỗi kết nối timeout, sai mật khẩu để script không bị crash | **Khối lệnh try...except** |
| **33** | Phương thức HTTP dùng để nạp / thêm mới Flow Rule lên Ryu | **POST** (vào endpoint `/stats/flowentry/add`) |
| **34** | Phương thức HTTP dùng để xóa quy tắc Flow Rule giải phóng RAM | **DELETE** (vào endpoint `/stats/flowentry/delete`) |
| **35** | Thông số tổng số bytes dữ liệu nhận và truyền qua cổng Switch | `rx_bytes` (nhận) và `tx_bytes` (truyền) |
| **36** | Giao thức thay thế CLI, quản lý cấu hình chuẩn hóa IETF | **NETCONF** (RFC 6241) |
| **37** | Cổng mặc định và giao thức truyền tải của NETCONF | **Cổng TCP 830 qua SSH, dùng định dạng XML** |
| **38** | Ngôn ngữ mô hình hóa cấu trúc dữ liệu mạng dạng cây cho NETCONF | **YANG** (RFC 6020 / 7950) |
| **39** | Thư viện Python chính thức làm việc với giao thức NETCONF | **ncclient** |
| **40** | Chuẩn Wi-Fi cổ điển chạy ở băng tần 5 GHz, tốc độ 54 Mbps | **IEEE 802.11a** |
| **41** | Chuẩn Wi-Fi cổ điển chạy ở 2.4 GHz, tốc độ 11 Mbps | **IEEE 802.11b** |
| **42** | Chuẩn Wi-Fi cổ điển chạy ở 2.4 GHz, tốc độ 54 Mbps | **IEEE 802.11g** |
| **43** | Chuẩn Wi-Fi 4 (chạy cả 2.4 và 5 GHz, hỗ trợ MIMO, 600 Mbps) | **IEEE 802.11n** |
| **44** | Chuẩn Wi-Fi 5 (CHỈ chạy ở 5 GHz, hỗ trợ MU-MIMO, đạt Gbps) | **IEEE 802.11ac** |
| **45** | Chuẩn Wi-Fi 6 (hỗ trợ OFDMA, Target Wake Time, 1024-QAM) | **IEEE 802.11ax** |
| **46** | Chuẩn Wi-Fi 6E có điểm gì đặc biệt so với Wi-Fi 6 | **Bổ sung hoạt động trên băng tần mới 6 GHz** |
| **47** | Chuẩn Wi-Fi 7 (kênh 320 MHz, 4096-QAM, tính năng MLO) | **IEEE 802.11be** |
| **48** | Giải quyết bài toán nút ẩn (Hidden Node Problem) trong Wi-Fi | **Cơ chế bắt tay RTS/CTS** (trong CSMA/CA) |
| **49** | Cơ chế cảm nhận sóng ảo cho biết thời gian kênh đang bận | **NAV (Network Allocation Vector)** |
| **50** | Chuẩn bảo mật dùng RC4, IV 24-bit, CRC-32 cực kỳ lỗi thời | **WEP (Wired Equivalent Privacy)** |
| **51** | Thuật toán mã hóa tiêu chuẩn của WPA2 | **AES-CCMP** |
| **52** | Lỗ hổng tấn công cài lại khóa trên bắt tay 4 bước WPA2 | **KRACK (Key Reinstallation Attack)** |
| **53** | WPA3-Personal dùng cơ chế gì chống đoán mật khẩu offline | **Giao thức SAE (Dragonfly Handshake / Elliptic Curve)** |
| **54** | Mã hóa và bảo vệ khung quản lý Wi-Fi (chống Deauth Flood) | **IEEE 802.11w (PMF - Protected Management Frames)** |
| **55** | Ba thực thể trong mô hình xác thực IEEE 802.1X | **Supplicant (Client) - Authenticator (Switch/AP) - Auth Server (RADIUS)** |
| **56** | Xác thực EAP bảo mật cao nhất, dùng chứng chỉ số 2 chiều | **EAP-TLS** |
| **57** | Xác thực EAP phổ biến nhất, tạo tunnel TLS rồi dùng mật khẩu | **PEAP (Protected EAP / MS-CHAPv2)** |
| **58** | Ngăn các thiết bị kết nối cùng AP nói chuyện trực tiếp với nhau | **Client Isolation (AP Isolation)** |
| **59** | Bảo vệ Wi-Fi mở ở quán cafe không cần mật khẩu vẫn mã hóa sóng | **OWE (Wi-Fi Enhanced Open / RFC 8110)** |
| **60** | Dựng AP giả mạo trùng tên SSID và MAC để bẫy người dùng | **Tấn công Evil Twin (Song sinh ác quỷ)** |
| **61** | Lái xe/di chuyển dò quét và vẽ bản đồ các trạm Wi-Fi yếu | **Wardriving** |
| **62** | Hệ thống cảm biến chuyên dụng 24/7 phát hiện và diệt Rogue AP | **WIPS (Wireless Intrusion Prevention System)** |
| **63** | IPsec Transport Mode khác Tunnel Mode ở điểm cốt lõi nào | **Transport giữ nguyên IP Header gốc; Tunnel đóng gói toàn bộ gói cũ và thêm New IP Header** |
| **64** | Bốn nguyên lý bảo mật bắt buộc của VPN truyền thống | **Xác thực (Auth), Mã hóa (Encryption), Toàn vẹn (Integrity), Đường hầm (Tunneling)** |

---

## PHẦN 2: 6 BẢNG THẦN CHÚ SO SÁNH (HỌC THUỘC ĐỂ KHÔNG BỊ LỪA)

### Bảng 1: Mạng Truyền Thống vs Mạng SDN
| Tiêu chí | Mạng Truyền Thống | Mạng SDN Hiện Đại |
| :--- | :--- | :--- |
| **Mặt phẳng điều khiển (Control Plane)** | Nằm tích hợp bên trong từng thiết bị (Phân tán) | Tách rời hoàn toàn, tập trung tại **SDN Controller** |
| **Mặt phẳng dữ liệu (Data Plane)** | Nằm bên trong thiết bị (chuyển tiếp bằng ASIC) | Vẫn nằm ở thiết bị (chuyển tiếp bằng ASIC) |
| **Cách thức cấu hình** | Thủ công từng con một (**Box-by-Box** qua CLI) | Tự động hóa đồng loạt qua API (**North/Southbound**) |
| **Tầm nhìn mạng (Visibility)** | Cục bộ (Local View) | Toàn cảnh toàn cục (**Global Network View**) |
| **Khả năng phụ thuộc hãng** | Rất cao (**Vendor Lock-in**) | Độc lập phần cứng nhờ chuẩn mở (**OpenFlow**) |
| **Bẫy trắc nghiệm cần nhớ** | Sai nếu chọn *"SDN loại bỏ hết Router/Switch"* | SDN chỉ tách phần trí tuệ, phần cứng chuyển tiếp vẫn còn! |

---

### Bảng 2: Sự Tiến Hóa Chuẩn Wi-Fi (IEEE 802.11)
| Chuẩn | Tên gọi | Băng tần | Tốc độ lý thuyết | Đặc điểm nhận dạng thi |
| :---: | :---: | :---: | :---: | :--- |
| **802.11b** | Cổ điển | 2.4 GHz | 11 Mbps | Số nhỏ nhất, chỉ 11 Mbps ở 2.4 GHz |
| **802.11a** | Cổ điển | **CHỈ 5 GHz** | 54 Mbps | Chuẩn cổ điển duy nhất chạy 5 GHz |
| **802.11g** | Cổ điển | 2.4 GHz | 54 Mbps | Tốc độ 54 Mbps nhưng chạy ở 2.4 GHz |
| **802.11n** | **Wi-Fi 4** | 2.4 & 5 GHz | 600 Mbps | Bắt đầu có **MIMO**, hỗ trợ 2 băng tần |
| **802.11ac** | **Wi-Fi 5** | **CHỈ 5 GHz** | Nhiều Gbps | Nhớ chữ **ac** = **CHỈ 5 GHz**, hỗ trợ **MU-MIMO** |
| **802.11ax** | **Wi-Fi 6** | 2.4 & 5 GHz | 9.6 Gbps | Công nghệ **OFDMA**, Target Wake Time (TWT) |
| **Wi-Fi 6E** | Wi-Fi 6E | **Thêm 6 GHz** | 9.6 Gbps | Chữ **E** = Mở rộng thêm băng tần mới **6 GHz** |
| **802.11be** | **Wi-Fi 7** | 2.4, 5 & 6 GHz | 46 Gbps | Kênh 320 MHz, điều chế 4096-QAM, tính năng MLO |

---

### Bảng 3: Xác Thực 802.1X (EAP-TLS vs PEAP vs EAP-TTLS)
| Giao thức | Phía Server RADIUS | Phía Client (Máy người dùng) | Đánh giá & Đặc điểm nhận diện thi |
| :--- | :--- | :--- | :--- |
| **EAP-TLS** | BẮT BUỘC CÓ | **BẮT BUỘC CÓ (Certificate)** | **Bảo mật cao nhất**; xác thực 2 chiều bằng chứng chỉ; không sợ lộ mật khẩu |
| **PEAP** | BẮT BUỘC CÓ | **KHÔNG CẦN (Dùng Mật khẩu)** | **Phổ biến nhất doanh nghiệp**; Server dựng TLS tunnel trước, client gửi pass bên trong (MS-CHAPv2) |
| **EAP-TTLS** | BẮT BUỘC CÓ | KHÔNG BẮT BUỘC | Tương tự PEAP, hỗ trợ nhiều phương thức định danh linh hoạt |

---

### Bảng 4: IPsec Transport Mode vs Tunnel Mode
| Đặc điểm cấu trúc gói tin | Transport Mode | Tunnel Mode |
| :--- | :--- | :--- |
| **IP Header gốc ban đầu** | **GIỮ NGUYÊN (Không mã hóa)** | **BỊ ĐÓNG GÓI VÀ MÃ HÓA HOÀN TOÀN BÊN TRONG** |
| **IP Header mới (New IP Header)** | **KHÔNG CÓ** | **ĐƯỢC BỔ SUNG MỚI BÊN NGOÀI CÙNG** |
| **Phần dữ liệu được bảo vệ** | Chỉ bảo vệ phần dữ liệu tải (**Payload**) | Bảo vệ **toàn bộ gói tin IP ban đầu** |
| **Mục đích & Phạm vi sử dụng** | **Host-to-Host** (Máy chủ đến Máy chủ) | **Site-to-Site** (Gateway-to-Gateway nối chi nhánh) |

---

### Bảng 5: Vũ Trụ Thư Viện Lập Trình Mạng Python
| Thư viện / Công cụ | Bản chất kỹ thuật | Dấu hiệu nhận biết đáp án đúng |
| :--- | :--- | :--- |
| **Paramiko** | SSHv2 thuần cấp thấp | Thư viện nền tảng, phải tự viết code đọc buffer và ngắt trang thủ công |
| **Netmiko** | Bọc trên Paramiko, tối ưu riêng cho mạng | Tự động tắt phân trang (`--More--`), gửi chuỗi lệnh CLI (`send_command`, `send_config_set`) |
| **NAPALM** | Trừu tượng hóa đa hãng (Multi-vendor) | Trả về dữ liệu chuẩn hóa dạng Dict/JSON, hỗ trợ `get_facts()`, cơ chế commit và rollback |
| **Nornir** | Automation Framework thuần Python | Xử lý đa luồng (**Multithreading**) cực nhanh, kiểm soát logic 100% bằng cú pháp Python |
| **ncclient** | Client cho giao thức NETCONF | Kết nối qua SSH cổng 830, gửi các lệnh RPC bằng XML (`<get-config>`, `<edit-config>`) |
| **Ansible** | Hệ thống tự động hóa **Agentless** | Không cần code Python trực tiếp, viết Playbook bằng cú pháp YAML |

---

## PHẦN 3: SỔ TAY CON SỐ VÀNG & PORT MẠNG PHẢI NHỚ

- **Cổng TCP 6653 (và cũ 6633):** Cổng kênh an toàn (Secure Channel) giữa SDN Controller và OpenFlow Switch.
- **Cổng TCP 830:** Cổng mặc định của giao thức NETCONF chạy qua kênh vận chuyển bảo mật SSH.
- **Cổng UDP 1812 & 1813:** Cổng dịch vụ máy chủ xác thực RADIUS (1812: Authentication/Authorization, 1813: Accounting).
- **Cổng UDP 161 & 162:** Cổng dịch vụ quản trị SNMP (161: Polling GET/SET từ NMS, 162: SNMP Trap cảnh báo từ thiết bị).
- **Cổng TCP 22:** Giao thức SSH điều khiển từ xa an toàn.
- **24-bit IV (Vector khởi tạo):** Điểm yếu toán học chí mạng của giao thức bảo mật WEP, gây trùng lặp khóa dẫn đến bị giải mã dễ dàng.
- **Bắt tay 4 bước (4-Way Handshake):** Quy trình trao đổi nonce và thiết lập khóa phiên PTK trong chuẩn WPA2/WPA3.
- **Bộ mã hóa 192-bit CNSA (Suite B):** Chuẩn bảo mật tối tân trong WPA3-Enterprise sử dụng AES-256-GCM và SHA-384.
- **Độ sẵn sàng Five Nines (99.999%):** Tiêu chuẩn mạng doanh nghiệp cao cấp, thời gian ngừng hoạt động tối đa chỉ 5 phút 15 giây mỗi năm.
- **IEEE 802.11w:** Tiêu chuẩn bổ sung PMF (Protected Management Frames) mã hóa bảo vệ các khung quản lý vô tuyến (Deauth/Disassoc).
- **RFC 6241 & RFC 6020:** Tiêu chuẩn IETF lần lượt định nghĩa giao thức NETCONF và ngôn ngữ mô hình hóa dữ liệu YANG.

---

## PHẦN 4: 10 CÂU BẪY TRẮC NGHIỆM DỄ MẤT ĐIỂM NHẤT

> [!CAUTION]
> **Bẫy 1:** *"Mạng SDN loại bỏ hoàn toàn Router và Switch phần cứng trong mạng."*  
> ➔ **SAI HOÀN TOÀN!** SDN chỉ chuyển bộ não điều khiển (Control Plane) lên Controller. Switch và Router phần cứng vẫn tồn tại ở Data Plane để chuyển tiếp gói tin tốc độ cao bằng chip ASIC.

> [!CAUTION]
> **Bẫy 2:** *"Chuẩn 802.11ac hỗ trợ cả 2 băng tần 2.4 GHz và 5 GHz."*  
> ➔ **SAI!** Chuẩn 802.11ac (Wi-Fi 5) **CHỈ hoạt động duy nhất ở băng tần 5 GHz**. Chuẩn chạy song song cả 2 dải tần là 802.11n (Wi-Fi 4) và 802.11ax (Wi-Fi 6).

> [!CAUTION]
> **Bẫy 3:** *"Hàm `json.loads()` dùng để chuyển Python Dictionary thành chuỗi JSON."*  
> ➔ **NGƯỢC RỒI!** `loads` là viết tắt của *load string* (đọc chuỗi JSON biến thành Python Dict). Ngược lại, `dumps` (*dump string*) mới là hàm xuất Python Dict thành chuỗi văn bản JSON.

> [!CAUTION]
> **Bẫy 4:** *"Trong mô hình Zero Trust, thiết bị đã kết nối dây LAN nội bộ thì mặc định được tin cậy."*  
> ➔ **SAI!** Zero Trust mang nguyên tắc *"Không bao giờ tin tưởng, luôn luôn xác thực"* - dù cắm dây mạng bên trong công ty vẫn phải bị xác thực danh tính liên tục.

> [!CAUTION]
> **Bẫy 5:** *"Giao thức EAP-TLS chỉ cần cài đặt chứng chỉ số trên máy chủ RADIUS."*  
> ➔ **SAI!** Đó là PEAP. Còn EAP-TLS là cơ chế xác thực hai chiều (Mutual Authentication), **BẮT BUỘC cài đặt chứng chỉ số trên CẢ máy Client lẫn Server RADIUS**.

> [!CAUTION]
> **Bẫy 6:** *"IPsec Transport Mode bổ sung thêm một New IP Header bên ngoài gói tin."*  
> ➔ **SAI!** Transport Mode **GIỮ NGUYÊN IP Header gốc**. Chỉ có Tunnel Mode mới bổ sung New IP Header để bao bọc che giấu toàn bộ gói IP cũ.

> [!CAUTION]
> **Bẫy 7:** *"Khi Switch OpenFlow không tìm thấy quy tắc khớp, nó sẽ tự động xóa bảng luồng."*  
> ➔ **SAI!** Nó sẽ kích hoạt cơ chế Table-Miss: Gửi thông điệp Packet-In lên Controller để xin chỉ thị hoặc Drop gói tin.

> [!CAUTION]
> **Bẫy 8:** *"Thư viện Netmiko là công cụ Agentless chạy bằng các tệp kịch bản YAML."*  
> ➔ **LẪN LỘN!** Đó là Ansible. Netmiko là một thư viện Python, tương tác trực tiếp bằng code Python qua giao thức SSH.

> [!CAUTION]
> **Bẫy 9:** *"Chỉ số Throughput và Bandwidth là hai khái niệm hoàn toàn giống nhau."*  
> ➔ **KHÁC NHAU!** Bandwidth là dung lượng lý thuyết tối đa của đường truyền. Throughput là lượng dữ liệu **THỰC TẾ** truyền tải thành công trong một khoảng thời gian.

> [!CAUTION]
> **Bẫy 10:** *"Chuẩn OWE (Wi-Fi Enhanced Open) bắt buộc người dùng nhập mật khẩu phức tạp."*  
> ➔ **SAI!** OWE được tạo ra cho mạng công cộng (quán cafe, sân bay) **KHÔNG CẦN MẬT KHẨU** nhưng sóng vô tuyến giữa client và AP vẫn được tự động mã hóa cơ hội (Opportunistic Wireless Encryption).
