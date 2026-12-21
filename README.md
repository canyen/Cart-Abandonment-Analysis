**Dự án:** Phân tích hành vi bỏ giỏ hàng và hiệu quả chiến dịch marketing  
**Dữ liệu:** NovaRetail E-Commerce Marketing Analytics Dataset v1.0  
**Quy mô:** 10.000 khách hàng, 30 biến, 5 nhóm chiến dịch  
**Ngày cập nhật báo cáo:** 20/12/2026

**Phạm vi:** Quy trình 9 bước từ chuẩn bị dữ liệu, phân tích thêm giỏ và mua hàng đến đánh giá phương án chọn chiến dịch theo lợi nhuận.

> **Lưu ý quan trọng:** NovaRetail là dữ liệu tổng hợp phục vụ giảng dạy. Mọi kết quả trong báo cáo chỉ minh họa phương pháp phân tích, không phải bằng chứng về khách hàng hoặc thị trường thực tế.

---

## 1. Tóm tắt điều hành

Trong 10.000 khách, 2.789 khách đã thêm ít nhất một sản phẩm vào giỏ. Có 1.622 khách trong số này không phát sinh giao dịch trước khi phiên kết thúc, tương ứng tỷ lệ bỏ giỏ **58,2%**. Tỷ lệ quan sát trong nhóm đối chứng là **69,9%**. Khách đã mua trong phiên vẫn được tính là đã mua nếu số lượng mua ít hơn số lượng thêm.

Tất cả chiến dịch đều làm tăng có ý nghĩa thống kê tỷ lệ thêm giỏ và tỷ lệ mua so với đối chứng sau khi hiệu chỉnh Holm. Tuy nhiên, xét chỉ tiêu tài chính đã điều chỉnh theo hồ sơ khách hàng, chỉ **email cá nhân hóa** tạo ra mức tăng lợi nhuận ròng và doanh thu 90 ngày có ý nghĩa thống kê:

- Tăng tỷ lệ thêm giỏ: **5,9 điểm phần trăm**.
- Tăng tỷ lệ mua: **7,2 điểm phần trăm**.
- Tăng lợi nhuận ròng: **£2,59/khách**; KTC 95%: **£1,76–£3,42**.
- Tăng doanh thu 90 ngày: **£4,60/khách**; KTC 95%: **£2,08–£7,12**.
- Chi phí bình quân: **£0,07/khách**; ROMI mô tả: **38,0 lần** theo định nghĩa của dự án.

Trong mô hình hành vi, các lượt xem trang sản phẩm và thời lượng phiên đi cùng odds thêm giỏ cao hơn và odds không mua thấp hơn trong nhóm đã có giỏ. Trên tập kiểm tra tháng 10–12, AUC đạt **0,654** cho thêm giỏ và **0,643** cho bỏ giỏ với bộ biến cả phiên.

Chưa có đủ bằng chứng về khác biệt tác động lên lợi nhuận theo hạng thành viên, thiết bị, trạng thái khách mới/cũ hoặc RFM. Trong đánh giá ngoài mẫu bằng IPW, bốn quy tắc chọn chiến dịch theo nhóm cho lợi nhuận ước tính trung bình thấp hơn **£0,03–£0,39/khách** so với phương án dùng email cá nhân hóa cho toàn bộ khách hàng.

**Khuyến nghị chính:** Trong phạm vi bộ dữ liệu này, chọn **email cá nhân hóa cho toàn bộ khách hàng**. Chưa nên triển khai quy tắc phân chiến dịch theo nhóm con khi chưa có bằng chứng về tương tác và chưa xác nhận kết quả trên dữ liệu thực tế.

---

## 2. Mục tiêu, câu hỏi và giả thuyết nghiên cứu

Nghiên cứu đo tỷ lệ khách thêm giỏ và tỷ lệ không mua khi đã có giỏ, đánh giá hiệu quả của các chiến dịch được gán ban đầu, rồi kiểm tra có nên chọn chiến dịch khác nhau cho từng nhóm khách hay không.

| Nhóm câu hỏi | Câu hỏi nghiên cứu | Kết quả tương ứng |
|---|---|---|
| Thực trạng và yếu tố liên quan đến bỏ giỏ | Trong số khách đối chứng đã thêm giỏ, tỷ lệ không mua trong phiên khác nhau thế nào theo RFM, hạng thành viên, khách mới/cũ, thiết bị và nguồn truy cập? Khi xét đồng thời hồ sơ, chiến dịch và hành vi trong phiên, yếu tố nào liên quan đến thêm giỏ trên toàn mẫu và yếu tố nào liên quan đến không mua trong nhóm có giỏ? | Bước 2–3 và 5, mục 5.1–5.2 và 5.4 |
| Tác động chiến dịch | So với đối chứng, từng chiến dịch làm thay đổi bao nhiêu tỷ lệ thêm giỏ, tỷ lệ mua, lợi nhuận ròng và doanh thu 90 ngày bình quân mỗi khách? Trong phân rã mô tả, phần chênh lệch nào gắn với việc có thêm giỏ và phần nào gắn với tỷ lệ mua trong nhóm có giỏ? | Bước 4 và 6, mục 5.3 và 5.5–5.6 |
| Hiệu quả kinh tế | Chiến dịch nào có lợi nhuận tăng thêm sau chi phí và ROMI cao nhất? | Bước 7, mục 5.7 |
| Tối ưu chiến dịch | Tác động lên lợi nhuận có khác theo các nhóm khách đã chọn không? Quy tắc chọn chiến dịch theo nhóm có vượt phương án chung trên dữ liệu giữ lại không? | Bước 8 và 9, mục 5.8 và 5.9 |

Các giả thuyết được đối chiếu với kết quả tại mục 6.1:

H1 - Trong nhóm khách hàng đối chứng đã thêm sản phẩm vào giỏ, tỷ lệ bỏ giỏ trong phiên có sự khác biệt theo ít nhất một trong các đặc điểm khách hàng và bối cảnh truy cập được nghiên cứu.

H2 - Mức độ tương tác của khách hàng trong phiên truy cập có mối liên hệ với khả năng thêm sản phẩm vào giỏ và khả năng bỏ giỏ trong phiên.

H3 - So với nhóm đối chứng, ít nhất một chiến dịch marketing làm tăng tỷ lệ mua hàng trong phiên trên toàn bộ khách hàng được phân vào nhóm tương ứng.

H4 - So với nhóm đối chứng, ít nhất một chiến dịch marketing làm tăng cả lợi nhuận ròng bình quân và doanh thu 90 ngày bình quân trên mỗi khách hàng được phân nhóm.

H5 - Tác động của chiến dịch marketing đến lợi nhuận ròng bình quân trên mỗi khách hàng khác nhau theo ít nhất một trong bốn đặc điểm gồm hạng thành viên, thiết bị truy cập, trạng thái khách hàng mới/cũ và phân khúc RFM.

---

## 3. Dữ liệu và thiết kế nghiên cứu

### 3.1 Nguồn và đơn vị phân tích

Dữ liệu sử dụng là **NovaRetail E-Commerce Marketing Analytics Dataset v1.0** (Salem, 2026), DOI [10.5281/zenodo.23001910](https://doi.org/10.5281/zenodo.23001910), giấy phép CC BY 4.0. Mỗi dòng biểu diễn một khách hàng giả lập và một cơ hội tiếp xúc chiến dịch trong năm 2025.

Bộ dữ liệu gồm:

- Thuộc tính trước chiến dịch: khu vực, tuổi, thiết bị, nguồn truy cập, hạng thành viên, thâm niên, lịch sử mua và chi tiêu.
- Nhóm chiến dịch được gán ngẫu nhiên.
- Hành vi trong phiên: mở/nhấp thông điệp, số trang và sản phẩm đã xem, thời lượng phiên, thêm giỏ.
- Kết quả: chuyển đổi, giá trị đơn hàng, lợi nhuận, mua lại và doanh thu trong 90 ngày.

### 3.2 Các nhóm thử nghiệm

| Nhóm | Số khách | Tỷ trọng |
|---|---:|---:|
| Đối chứng | 1.947 | 19,5% |
| Email thường | 1.947 | 19,5% |
| Email cá nhân hóa | 2.050 | 20,5% |
| Quảng cáo mạng xã hội trả phí | 2.078 | 20,8% |
| Giảm giá 10% | 1.978 | 19,8% |
| **Tổng** | **10.000** | **100,0%** |

### 3.3 Định nghĩa biến chính

- **Có giỏ (`has_cart = 1`):** đã thêm ít nhất một sản phẩm vào giỏ, tức `cart_additions > 0`.
- **Bỏ giỏ (`abandoned = 1`):** đã thêm ít nhất một sản phẩm vào giỏ và phiên kết thúc mà không có giao dịch mua, tức `cart_additions > 0` và `converted = 0`.
- **Tỷ lệ bỏ giỏ:** số phiên bỏ giỏ chia cho số phiên có giỏ. Nếu phiên có giao dịch, kể cả thêm hai sản phẩm nhưng mua một, phiên đó được tính là đã mua.
- **Khách mới:** `days_since_last_purchase = 999`; khi mô hình hóa, giá trị recency của nhóm này được đưa về 0 và được nhận diện bằng biến riêng `new_customer`.
- **Lợi nhuận trước chi phí marketing:** `gross_profit_gbp + marketing_cost_gbp`.
- **ROMI của dự án:** lợi nhuận tăng thêm trước chi phí marketing chia cho chi phí marketing; theo cách định nghĩa này, mức hòa vốn là 1.

### 3.4 Kiểm soát chất lượng dữ liệu

Quy trình giữ `None` trong `loyalty_tier` làm nhãn cho nhóm khách không có hạng thành viên. Ô trống ở `satisfaction_score` được đọc thành giá trị thiếu. Ngày được đọc theo định dạng ngày/tháng/năm. Mã kiểm tra rằng mọi khách mua hàng đều đã thêm giỏ.

### 3.5 Tạo phân khúc RFM

Ở bước chuẩn bị dữ liệu, khách đã từng mua được chấm điểm từ 1 đến 5 theo thời gian kể từ lần mua gần nhất (R), số lần mua trước đây (F) và chi tiêu lịch sử (M). Mã dùng xếp hạng phần trăm để những khách có cùng giá trị nhận cùng điểm, kể cả khi đổi thứ tự dòng. Khách có mã `999` được gán nhãn `Never purchased` và nằm ngoài bước chấm điểm. Nhãn `rfm_segment` sau đó được dùng ở các bước 3, 8 và 9.

---

## 4. Phương pháp nghiên cứu

| Bước | Phương pháp |
| --- | --- |
| **1. Chuẩn bị dữ liệu** | Xử lý ngày tháng và mã `999`, giữ nhãn `None`, tạo biến phân tích và phân khúc RFM. |
| **2. Phân tích phễu** | Thống kê khách không thoát nhanh, thêm giỏ, mua và tỷ lệ bỏ giỏ. Đối chiếu số lượng mua và số lượng thêm ở cấp phiên. |
| **3. Phân tích bỏ giỏ nền** | Trong nhóm đối chứng có giỏ, báo cáo cỡ mẫu, tỷ lệ, Chi-square, tần số kỳ vọng, Cramér’s V và p Holm. Dùng logistic đa biến để kiểm tra các mối liên hệ sau điều chỉnh theo hồ sơ. |
| **4. Kiểm tra cân bằng** | Tính chênh lệch trung bình chuẩn hóa (SMD) giữa từng nhóm chiến dịch và nhóm đối chứng. Dùng ngưỡng \|SMD\| < 0,1 để nhận diện mức cân bằng tương đối của các đặc điểm quan sát được. |
| **5. Thêm giỏ và không mua trong phiên** | Ước lượng mô hình logistic thêm giỏ trên toàn mẫu và mô hình không mua trên nhóm có giỏ. Cả hai dùng hồ sơ, nhóm chiến dịch và hành vi cả phiên. Đánh giá AUC trên tập kiểm tra theo thời gian và kiểm định chéo bổ sung cho mô hình bỏ giỏ. |
| **6. Tác động chiến dịch** | Ước lượng chênh lệch so với đối chứng về tỷ lệ thêm giỏ, tỷ lệ mua, lợi nhuận mỗi khách và doanh thu 90 ngày bằng OLS có biến kiểm soát và sai số chuẩn vững HC3. Hiệu chỉnh Holm theo từng chỉ tiêu. Phân rã **mô tả** chênh lệch tỷ lệ mua. |
| **7. Hiệu quả kinh tế** | Tính chi phí mỗi khách, lợi nhuận tăng thêm sau chi phí tiếp thị và ROMI dựa trên lợi nhuận tăng thêm trước chi phí tiếp thị. |
| **8. Tác động theo nhóm khách** | Dùng kiểm định Wald cho tương tác giữa chiến dịch và hạng thành viên, thiết bị, trạng thái khách mới/cũ hoặc phân khúc RFM. Đánh giá ý nghĩa bằng giá trị *p* sau hiệu chỉnh Holm. |
| **9. Đánh giá phương án chọn chiến dịch** | Qua 200 lần chia, học quy tắc và ngưỡng RFM trên tập huấn luyện rồi đánh giá lợi nhuận bằng IPW trên tập giữ lại. Áp dụng ngưỡng cỡ mẫu và báo cáo phân bố chênh lệch qua các lần chia. |

Bước 5 phân tích mối liên hệ của hồ sơ khách hàng, nhóm chiến dịch và hành vi cả phiên với hai kết quả ở hai mẫu tương ứng. Bước 6 ước lượng tác động của chiến dịch theo phân bổ ban đầu (ITT) trên toàn bộ khách, có điều chỉnh đặc điểm hồ sơ trước phiên. Bước 7 đánh giá hiệu quả kinh tế, Bước 8 kiểm định tương tác theo nhóm khách và Bước 9 đánh giá lợi nhuận của chính sách chọn chiến dịch trên tập giữ lại.

---

## 5. Kết quả và diễn giải theo quy trình

Kết luận giả thuyết được ghi tại mục có phép kiểm định tương ứng. Mức ý nghĩa là 5%, dùng p Holm cho các nhóm kiểm định đã nêu trong phương pháp. Không bác bỏ H₀ nghĩa là dữ liệu chưa đủ bằng chứng cho giả thuyết nghiên cứu, chưa đủ để kết luận các nhóm giống nhau.

### 5.1 Phễu chuyển đổi và bỏ giỏ

Bước 2 mô tả đường đi **toàn bộ khách → có giỏ → mua**. Trên toàn mẫu, **27,9%** khách thêm giỏ và **11,7%** khách mua. Trong nhóm đã có giỏ, **41,8%** mua và **58,2%** không mua trong phiên.

| Nhóm | Khách | Không thoát | Có giỏ | Mua | Bỏ giỏ | Tỷ lệ bỏ giỏ |
|---|---:|---:|---:|---:|---:|---:|
| Đối chứng | 1.947 | 1.188 | 459 | 138 | 321 | 69,9% |
| Email thường | 1.947 | 1.271 | 542 | 200 | 342 | 63,1% |
| Email cá nhân hóa | 2.050 | 1.408 | 605 | 292 | 313 | 51,7% |
| Quảng cáo MXH trả phí | 2.078 | 1.390 | 606 | 250 | 356 | 58,7% |
| Giảm giá 10% | 1.978 | 1.357 | 577 | 287 | 290 | 50,3% |
| **Tổng** | **10.000** | **6.614** | **2.789** | **1.167** | **1.622** | **58,2%** |

**Cách đọc theo chiến dịch.** Email cá nhân hóa có 605/2.050 khách thêm giỏ (**29,5%**) và 292/2.050 khách mua (**14,2%**). Ở đối chứng, hai tỷ lệ tương ứng là **23,6%** và **7,1%**. Khi đổi mẫu số sang khách đã có giỏ, tỷ lệ hoàn tất mua là **48,3%** và **30,1%**. Giảm giá 10% có tỷ lệ bỏ giỏ quan sát thấp nhất (**50,3%**), tiếp theo là email cá nhân hóa (**51,7%**). Các tỷ lệ có điều kiện này giúp mô tả phễu. Ước lượng tác động của việc gán chiến dịch dùng toàn bộ khách ở mục 5.5.

**Vị trí của chỉ số không thoát.** Có **6.614 khách không thoát** và **480 khách vừa được ghi nhận thoát vừa có giỏ**. Vì vậy, cột không thoát là chỉ số tương tác riêng, còn tỷ lệ bỏ giỏ dùng mọi khách có giỏ. [Biểu đồ các chỉ số phễu](outputs/charts/02_funnel.png).

**Liên hệ với giả thuyết:** Các tỷ lệ phễu là kết quả mô tả. Mục 5.2 kiểm định khác biệt tỷ lệ bỏ giỏ theo nhóm khách (H1), còn mục 5.5 kiểm định tác động lên tỷ lệ mua (H3).

Trong 2.789 phiên có giỏ, **1.622** không mua, **222** có mua nhưng số lượng mua ít hơn số lượng thêm, **550** mua bằng số lượng thêm và **395** mua nhiều hơn số lượng thêm ghi nhận. Hai cột số lượng là tổng ở cấp phiên. Chênh lệch giữa chúng chỉ dùng để mô tả số lượng quan sát được. Xem [bảng đối chiếu theo chiến dịch](outputs/02_cart_quantities.csv).

### 5.2 Tỷ lệ bỏ giỏ nền theo nhóm khách

Phân tích được giới hạn ở 459 khách có giỏ thuộc nhóm đối chứng để tránh trộn tác động của chiến dịch vào đặc điểm nền. Không biến nào có liên hệ với bỏ giỏ ở mức 5% sau hiệu chỉnh Holm.

| Biến | Cramér's V | p thô | p sau Holm | Kết luận |
|---|---:|---:|---:|---|
| Hạng thành viên | 0,159 | 0,009 | 0,082 | Chưa có ý nghĩa sau hiệu chỉnh |
| Phân khúc RFM | 0,162 | 0,062 | 0,494 | Không có ý nghĩa |
| Nguồn truy cập | 0,103 | 0,300 | 1,000 | Không có ý nghĩa |
| Tháng | 0,106 | 0,924 | 1,000 | Không có ý nghĩa |
| Các biến còn lại | 0,000–0,092 | 0,427–1,000 | 1,000 | Không có ý nghĩa |

**Khác biệt mô tả.** Tỷ lệ bỏ giỏ là **77,0%** trong nhóm không có hạng thành viên (191 khách), **71,4%** ở Bronze (112), **60,3%** ở Gold (58) và **60,2%** ở Silver (98). Trong các phân khúc RFM, tỷ lệ quan sát dao động từ **59,6%** ở Champions đến **82,9%** ở Loyal. Những tỷ lệ này gợi ý nhóm cần khảo sát thêm. Kiểm định trên chín biến cho p Holm **0,082** với hạng thành viên và **0,494** với RFM, nên H1 chưa được ủng hộ ở mức 5%.

Kiểm tra điều kiện Chi-square cho thấy ô có tần số kỳ vọng thấp nhất là **9,02** và không có ô nào dưới 5 trong chín bảng. Cỡ mẫu và tỷ lệ từng mức được lưu trong [bảng tỷ lệ nền](outputs/03_baseline_rates.csv).

**So sánh từng mức sau điều chỉnh.** Logistic trên cùng 459 khách kiểm soát đồng thời hồ sơ và bối cảnh truy cập. Mô hình dùng các biến lịch sử mua và chi tiêu gốc thay cho nhãn RFM. So với Bronze, Gold có OR **0,578** (KTC 95% **0,284–1,176**) và Silver có OR **0,627** (KTC 95% **0,344–1,143**). Hai ước lượng có hướng giảm odds không mua, nhưng khoảng tin cậy đều chứa 1 và từng hệ số chưa đạt ngưỡng Holm 5%. [Kết quả logistic theo từng hệ số](outputs/03_adjusted_baseline.csv).

**Kiểm định chung cho H2.** Kiểm định tỷ số hợp lý bổ sung so sánh hai mô hình logistic trên đúng 459 khách và cùng bộ biến điều chỉnh. Mô hình đầy đủ có hạng thành viên, mô hình rút gọn bỏ cả biến này. Kết quả **χ²(3) = 8,71, p thô = 0,033** cho thấy tín hiệu ở cấp toàn biến. Đây là phép kiểm định bổ sung ngoài bảng hệ số của quy trình chạy chính. Kết quả có tính khám phá và chưa xác nhận hạng nào khác Bronze. H1 và H2 dùng hai phép kiểm định khác nhau. H1 so sánh tỷ lệ chưa điều chỉnh và xét Holm trên chín biến. H2 kiểm tra đóng góp chung của hạng thành viên trong mô hình có điều chỉnh.

**Kết luận giả thuyết:**

- **H1 chưa được ủng hộ.** Chưa bác bỏ H₀ về tỷ lệ bỏ giỏ bằng nhau theo hạng thành viên (p Holm = 0,082) hoặc theo RFM (p Holm = 0,494).
- **H2 có tín hiệu ủng hộ ở mức khám phá.** Phép kiểm định chung bác bỏ H₀ rằng tất cả hệ số của hạng thành viên bằng 0 ở ngưỡng 5% theo p thô. Các so sánh từng hạng với Bronze chưa đạt ngưỡng Holm.

### 5.3 Kiểm tra cân bằng trước chiến dịch

| Chiến dịch so với đối chứng | \|SMD\| lớn nhất | Đạt ngưỡng < 0,1 |
|---|---:|:---:|
| Email thường | 0,067 | Có |
| Email cá nhân hóa | 0,054 | Có |
| Quảng cáo MXH trả phí | 0,080 | Có |
| Giảm giá 10% | 0,086 | Có |

Tất cả nhóm có `|SMD|` lớn nhất dưới 0,1. Ví dụ, giá trị lớn nhất của email cá nhân hóa là **0,054**, cho thấy chênh lệch nhỏ trên các biến hồ sơ đã kiểm tra. Đây là chẩn đoán cân bằng quan sát được. Cơ sở để diễn giải tác động trong Bước 6 là thiết kế gán chiến dịch ngẫu nhiên. [Kết quả SMD đầy đủ](outputs/04_smd_full.csv).

**Liên hệ với giả thuyết:** Kiểm tra cân bằng giúp đánh giá cơ sở so sánh trước khi kiểm định H3 ở mục 5.5.

### 5.4 Thêm giỏ và không mua trong phiên

Hai mô hình logistic dùng cùng bộ biến hồ sơ, nhóm chiến dịch và hành vi tổng hợp trong phiên. OR trên 1 biểu thị odds của kết quả đang xét cao hơn và OR dưới 1 biểu thị odds thấp hơn khi giữ cố định các biến khác. Hai bảng kết quả trình bày đủ 35 hệ số của mỗi mô hình. KTC 95% là khoảng tin cậy chưa hiệu chỉnh nhiều phép thử. Cột p Holm dùng để xác định hệ số đạt ngưỡng 5% trong từng mô hình.

#### 5.4.1 Yếu tố liên quan đến thêm giỏ (`has_cart`)

Trên 10.000 khách, 2.789 khách (27,9%) có `cart_additions > 0` và được gán `has_cart = 1`. Hạng Gold và Silver có odds thêm giỏ cao hơn hạng Bronze lần lượt khoảng **42,5%** và **28,1%**. Mỗi lượt xem trang sản phẩm tăng thêm và mỗi phút phiên tăng thêm đi cùng odds thêm giỏ cao hơn lần lượt **14,9%** và **7,6%**. Cả bốn hệ số đạt ngưỡng Holm 5%.

| Yếu tố hoặc mức so sánh | OR thêm giỏ | KTC 95% | p Holm | Đạt ngưỡng 5% |
|---|---:|---:|---:|---|
| Giảm giá 10% so với đối chứng | 1,0543 | 0,9035–1,2303 | 1,0000 | Chưa đạt |
| Email thường so với đối chứng | 1,0526 | 0,9044–1,2250 | 1,0000 | Chưa đạt |
| Quảng cáo MXH so với đối chứng | 1,1306 | 0,9746–1,3115 | 1,0000 | Chưa đạt |
| Email cá nhân hóa so với đối chứng | 1,0804 | 0,9292–1,2562 | 1,0000 | Chưa đạt |
| Khu vực Midlands so với London | 1,0429 | 0,9044–1,2027 | 1,0000 | Chưa đạt |
| Khu vực North so với London | 1,1059 | 0,9631–1,2698 | 1,0000 | Chưa đạt |
| Khu vực Scotland so với London | 1,0484 | 0,8851–1,2418 | 1,0000 | Chưa đạt |
| Khu vực South so với London | 1,0982 | 0,9601–1,2562 | 1,0000 | Chưa đạt |
| Khu vực Wales so với London | 1,0541 | 0,8595–1,2929 | 1,0000 | Chưa đạt |
| Tuổi 25–34 so với 18–24 | 0,9285 | 0,8004–1,0770 | 1,0000 | Chưa đạt |
| Tuổi 35–44 so với 18–24 | 0,9035 | 0,7764–1,0513 | 1,0000 | Chưa đạt |
| Tuổi 45–54 so với 18–24 | 0,9805 | 0,8366–1,1492 | 1,0000 | Chưa đạt |
| Tuổi 55+ so với 18–24 | 0,8508 | 0,7179–1,0084 | 1,0000 | Chưa đạt |
| Thiết bị Mobile so với Desktop | 1,0634 | 0,9603–1,1776 | 1,0000 | Chưa đạt |
| Thiết bị Tablet so với Desktop | 1,1344 | 0,9495–1,3552 | 1,0000 | Chưa đạt |
| Nguồn truy cập Organic Search so với Direct | 1,0609 | 0,9304–1,2096 | 1,0000 | Chưa đạt |
| Nguồn truy cập Paid Search so với Direct | 0,9993 | 0,8667–1,1522 | 1,0000 | Chưa đạt |
| Nguồn truy cập Referral so với Direct | 0,9941 | 0,8338–1,1851 | 1,0000 | Chưa đạt |
| Nguồn truy cập Social so với Direct | 0,9839 | 0,8472–1,1426 | 1,0000 | Chưa đạt |
| Hạng thành viên Gold so với Bronze | 1,4252 | 1,2013–1,6909 | 0,0016 | Có |
| Hạng thành viên không có hạng so với Bronze | 0,9181 | 0,8187–1,0296 | 1,0000 | Chưa đạt |
| Hạng thành viên Silver so với Bronze | 1,2807 | 1,1178–1,4674 | 0,0116 | Có |
| Danh mục ưa thích Electronics so với Beauty | 0,9876 | 0,8512–1,1458 | 1,0000 | Chưa đạt |
| Danh mục ưa thích Fashion so với Beauty | 0,9663 | 0,8409–1,1104 | 1,0000 | Chưa đạt |
| Danh mục ưa thích Home so với Beauty | 0,8403 | 0,7249–0,9741 | 0,6504 | Chưa đạt |
| Danh mục ưa thích Sports so với Beauty | 0,8704 | 0,7390–1,0252 | 1,0000 | Chưa đạt |
| Thêm 1 tháng thâm niên khách hàng | 0,9982 | 0,9944–1,0021 | 1,0000 | Chưa đạt |
| Thêm 1 lần mua trước đây | 1,0412 | 0,9975–1,0868 | 1,0000 | Chưa đạt |
| Thêm 1 ngày từ lần mua gần nhất | 1,0006 | 0,9995–1,0017 | 1,0000 | Chưa đạt |
| Khách mới so với khách cũ | 0,9784 | 0,8001–1,1964 | 1,0000 | Chưa đạt |
| Thêm £1 chi tiêu lịch sử | 0,9994 | 0,9987–1,0000 | 1,0000 | Chưa đạt |
| Có nhấp so với không nhấp chiến dịch | 1,1412 | 1,0096–1,2900 | 1,0000 | Chưa đạt |
| Thêm 1 lượt xem trang | 1,0304 | 0,9863–1,0766 | 1,0000 | Chưa đạt |
| Thêm 1 lượt xem trang sản phẩm | 1,1488 | 1,0812–1,2205 | 0,0002 | Có |
| Thêm 1 phút trong phiên | 1,0762 | 1,0553–1,0975 | < 0,0001 | Có |

#### 5.4.2 Yếu tố liên quan đến không mua trong phiên (`abandoned`)

Trong nhóm 2.789 khách đã thêm giỏ, 1.622 khách (58,2%) có `converted = 0`. Theo [từ điển dữ liệu](data/NovaRetail_Data_Dictionary_v1.0.xlsx), `converted` ghi nhận phiên có kết thúc bằng giao dịch mua hay không. So với đối chứng, nhóm giảm giá 10% và email cá nhân hóa có odds không mua thấp hơn lần lượt **40,3%** và **37,2%**. Mỗi lượt xem trang sản phẩm tăng thêm đi cùng odds không mua thấp hơn **17,3%**. Mỗi phút phiên tăng thêm đi cùng odds không mua thấp hơn **5,9%**. Cả bốn hệ số đạt ngưỡng Holm 5%. Các liên hệ với nhấp chiến dịch, khu vực Scotland và nhóm tuổi 35–44 có p-value thô dưới 0,05 nhưng chưa đạt ngưỡng sau hiệu chỉnh Holm.

| Yếu tố hoặc mức so sánh | OR không mua | KTC 95% | p Holm | Đạt ngưỡng 5% |
|---|---:|---:|---:|---|
| Giảm giá 10% so với đối chứng | 0,5970 | 0,4506–0,7908 | 0,0110 | Có |
| Email thường so với đối chứng | 1,0135 | 0,7632–1,3459 | 1,0000 | Chưa đạt |
| Quảng cáo MXH so với đối chứng | 0,7897 | 0,6005–1,0385 | 1,0000 | Chưa đạt |
| Email cá nhân hóa so với đối chứng | 0,6275 | 0,4761–0,8272 | 0,0303 | Có |
| Khu vực Midlands so với London | 0,9195 | 0,7145–1,1833 | 1,0000 | Chưa đạt |
| Khu vực North so với London | 0,9219 | 0,7226–1,1760 | 1,0000 | Chưa đạt |
| Khu vực Scotland so với London | 0,7271 | 0,5395–0,9799 | 1,0000 | Chưa đạt |
| Khu vực South so với London | 0,8836 | 0,6968–1,1204 | 1,0000 | Chưa đạt |
| Khu vực Wales so với London | 1,2743 | 0,8785–1,8482 | 1,0000 | Chưa đạt |
| Tuổi 25–34 so với 18–24 | 0,8406 | 0,6483–1,0899 | 1,0000 | Chưa đạt |
| Tuổi 35–44 so với 18–24 | 0,7119 | 0,5458–0,9286 | 0,3780 | Chưa đạt |
| Tuổi 45–54 so với 18–24 | 0,8504 | 0,6444–1,1222 | 1,0000 | Chưa đạt |
| Tuổi 55+ so với 18–24 | 0,9628 | 0,7119–1,3020 | 1,0000 | Chưa đạt |
| Thiết bị Mobile so với Desktop | 0,8782 | 0,7336–1,0513 | 1,0000 | Chưa đạt |
| Thiết bị Tablet so với Desktop | 0,7520 | 0,5511–1,0260 | 1,0000 | Chưa đạt |
| Nguồn truy cập Organic Search so với Direct | 0,9395 | 0,7456–1,1839 | 1,0000 | Chưa đạt |
| Nguồn truy cập Paid Search so với Direct | 0,8929 | 0,6946–1,1478 | 1,0000 | Chưa đạt |
| Nguồn truy cập Referral so với Direct | 0,9010 | 0,6605–1,2291 | 1,0000 | Chưa đạt |
| Nguồn truy cập Social so với Direct | 0,9296 | 0,7130–1,2120 | 1,0000 | Chưa đạt |
| Hạng thành viên Gold so với Bronze | 0,9078 | 0,6855–1,2021 | 1,0000 | Chưa đạt |
| Hạng thành viên không có hạng so với Bronze | 1,0403 | 0,8454–1,2802 | 1,0000 | Chưa đạt |
| Hạng thành viên Silver so với Bronze | 0,8447 | 0,6696–1,0655 | 1,0000 | Chưa đạt |
| Danh mục ưa thích Electronics so với Beauty | 1,1403 | 0,8800–1,4778 | 1,0000 | Chưa đạt |
| Danh mục ưa thích Fashion so với Beauty | 1,1558 | 0,9072–1,4725 | 1,0000 | Chưa đạt |
| Danh mục ưa thích Home so với Beauty | 0,9346 | 0,7215–1,2107 | 1,0000 | Chưa đạt |
| Danh mục ưa thích Sports so với Beauty | 0,9664 | 0,7260–1,2864 | 1,0000 | Chưa đạt |
| Thêm 1 tháng thâm niên khách hàng | 0,9983 | 0,9917–1,0050 | 1,0000 | Chưa đạt |
| Thêm 1 lần mua trước đây | 1,0035 | 0,9316–1,0810 | 1,0000 | Chưa đạt |
| Thêm 1 ngày từ lần mua gần nhất | 1,0006 | 0,9987–1,0025 | 1,0000 | Chưa đạt |
| Khách mới so với khách cũ | 0,9265 | 0,6400–1,3412 | 1,0000 | Chưa đạt |
| Thêm £1 chi tiêu lịch sử | 0,9996 | 0,9985–1,0008 | 1,0000 | Chưa đạt |
| Có nhấp so với không nhấp chiến dịch | 0,7982 | 0,6492–0,9816 | 0,9792 | Chưa đạt |
| Thêm 1 lượt xem trang | 0,9981 | 0,9292–1,0721 | 1,0000 | Chưa đạt |
| Thêm 1 lượt xem trang sản phẩm | 0,8272 | 0,7498–0,9126 | 0,0054 | Có |
| Thêm 1 phút trong phiên | 0,9413 | 0,9105–0,9731 | 0,0117 | Có |

Nhãn được tính ở cấp phiên. Ví dụ, có 158 phiên thêm hai sản phẩm và ghi nhận mua một sản phẩm. Những phiên này có `converted = 1` và `abandoned = 0`. Có thể thống kê riêng các phiên mua ít hơn số lượng đã thêm. Cần mã sản phẩm ở giỏ và đơn hàng để biết món nào bị bỏ lại. Dữ liệu cũng thiếu timestamp theo giỏ để đo khoảng chờ hoặc theo dõi khách quay lại mua sau khi phiên kết thúc.

AUC kiểm định chéo là 0,658 (độ lệch chuẩn 0,020), AUC trên giai đoạn T10–T12 là 0,643 và McFadden pseudo-R² là 0,077. AUC đo khả năng phân loại khi có số liệu tổng hợp cả phiên. Khả năng dự báo ngay lúc thêm giỏ chưa được đánh giá.

#### 5.4.3 Khả năng phân biệt và giới hạn dự báo

Cả hai mô hình sử dụng hồ sơ khách hàng, nhóm chiến dịch được phân bổ và bốn chỉ báo cả phiên gồm nhấp chiến dịch, số trang xem, lượt xem trang sản phẩm và thời lượng phiên. Mô hình phân loại được huấn luyện trên tháng 1–9 và đánh giá trên tháng 10–12 năm 2025.

| Kết quả | Số khách kiểm tra | AUC trên tập kiểm tra |
|---|---:|---:|
| Thêm giỏ trên toàn mẫu | 2.507 | 0,654 |
| Không mua trong nhóm đã thêm giỏ | 723 | 0,643 |

Trong nhóm có giỏ, mô hình xếp điểm bỏ giỏ của khách không mua cao hơn khách đã mua trong khoảng 64,3% số cặp (tính nửa điểm cho cặp bằng nhau). Kiểm định chéo phân tầng 5 phần, lặp lại 10 lần trên mẫu có giỏ, cho AUC trung bình 0,658 với độ lệch chuẩn 0,020. Hai cách đánh giá đều cho thấy khả năng phân biệt còn hạn chế. Lượt xem và thời lượng có thể phát sinh sau khi thêm giỏ, nên kết quả chưa đánh giá khả năng dự báo ngay lúc thêm giỏ. [Kết quả theo thời gian](outputs/08_prediction_time.csv) · [Kết quả kiểm định chéo](outputs/08_model_performance.csv).

**Liên hệ với giả thuyết:** Hai mô hình ở đây trả lời câu hỏi về hành vi trên nhiều nhóm chiến dịch. Kết luận H2 dùng riêng mô hình trên khách đối chứng có giỏ ở mục 5.2. AUC đánh giá khả năng dự báo, còn H2 kiểm tra liên hệ của toàn bộ biến hạng thành viên.

### 5.5 Tác động của chiến dịch

Các con số dưới đây là chênh lệch so với đối chứng sau khi điều chỉnh theo hồ sơ khách hàng. Bốn kết quả đều dùng **toàn bộ khách được phân vào mỗi nhóm**, kể cả khách không thêm giỏ hoặc không mua. Với hai biến nhị phân `has_cart` và `converted`, hệ số được trình bày bằng **điểm phần trăm**. Dấu `✓` cho biết p Holm dưới 0,05, với hiệu chỉnh riêng cho bốn so sánh trong mỗi chỉ tiêu.

![Tác động tài chính và khoảng tin cậy 95%](outputs/charts/05_financial_effects.png)

| Chiến dịch | Thêm giỏ | Mua hàng | Lợi nhuận ròng/khách | Doanh thu 90 ngày/khách |
|---|---:|---:|---:|---:|
| Email thường | +4,2 điểm % ✓ | +3,2 điểm % ✓ | +£0,59 | +£1,48 |
| Email cá nhân hóa | +5,9 điểm % ✓ | +7,2 điểm % ✓ | **+£2,59 ✓** | **+£4,60 ✓** |
| Quảng cáo MXH trả phí | +5,5 điểm % ✓ | +4,9 điểm % ✓ | +£0,84 | +£2,22 |
| Giảm giá 10% | +5,8 điểm % ✓ | **+7,6 điểm % ✓** | +£0,76 | +£1,44 |

Chi tiết về độ bất định của hai chỉ tiêu tài chính:

| Chiến dịch | KTC 95% lợi nhuận | p Holm | KTC 95% doanh thu 90 ngày | p Holm |
|---|---:|---:|---:|---:|
| Email thường | −£0,09 đến £1,28 | 0,088 | −£0,63 đến £3,59 | 0,340 |
| Email cá nhân hóa | **£1,76 đến £3,42** | **<0,001** | **£2,08 đến £7,12** | **0,0014** |
| Quảng cáo MXH trả phí | £0,08 đến £1,59 | 0,061 | £0,14 đến £4,30 | 0,110 |
| Giảm giá 10% | £0,12 đến £1,40 | 0,061 | −£0,81 đến £3,70 | 0,340 |

**Thêm giỏ và mua.** Cả bốn chiến dịch tăng tỷ lệ thêm giỏ và tỷ lệ mua so với đối chứng. Giảm giá 10% có mức tăng tỷ lệ mua ước tính lớn nhất (**7,6 điểm phần trăm**), kế đến là email cá nhân hóa (**7,2 điểm**). Mỗi chiến dịch được so với đối chứng. Hai ước lượng này chưa kiểm định trực tiếp giảm giá có tạo thêm nhiều đơn hàng hơn email cá nhân hóa hay không.

**Lợi nhuận và doanh thu 90 ngày.** Email cá nhân hóa tăng lợi nhuận ròng **£2,59/khách** và doanh thu 90 ngày **£4,60/khách** so với đối chứng. Các khoảng tin cậy 95% trong bảng chưa hiệu chỉnh nhiều phép thử. Ví dụ, khoảng lợi nhuận của quảng cáo MXH và giảm giá không chứa 0, nhưng p Holm của mỗi chiến dịch là **0,061**, cao hơn ngưỡng 5%. Vì vậy, kết luận về ưu thế tài chính dựa trên ước lượng, độ bất định và chi phí, bên cạnh số đơn tăng thêm. [Kết quả OLS và p-value đầy đủ](outputs/05_effects.csv).

**Kết luận giả thuyết:**

**H3 được ủng hộ.** Trên toàn bộ khách được phân nhóm, cả bốn chiến dịch làm tăng tỷ lệ mua so với đối chứng, với mức tăng ước lượng từ 3,16 đến 7,56 điểm phần trăm. Email cá nhân hóa còn làm tăng lợi nhuận ròng bình quân 2,59 £/khách (KTC 95% từ 1,76 đến 3,42 £). Khi hiệu chỉnh Holm chung cho tám so sánh của H3 (bốn chiến dịch × hai chỉ tiêu), cả năm kết quả trên vẫn đạt mức ý nghĩa 5%. Bảng tác động chính trình bày p Holm riêng theo từng chỉ tiêu.

### 5.6 Nguồn tạo ra mức tăng chuyển đổi

Trong dữ liệu, mọi khách có mua đều đã thêm giỏ. Do đó, **tỷ lệ mua toàn nhóm = tỷ lệ có giỏ × tỷ lệ mua trong nhóm có giỏ**. Phân rã dùng tỷ lệ quan sát để tách chênh lệch so với đối chứng. Thành phần thứ nhất lấy chênh lệch tỷ lệ có giỏ nhân với tỷ lệ hoàn tất mua của đối chứng. Thành phần thứ hai lấy chênh lệch tỷ lệ hoàn tất mua nhân với tỷ lệ có giỏ của chiến dịch. Hai thành phần cộng đúng bằng chênh lệch tỷ lệ mua quan sát.

![Nguồn tạo ra mức tăng chuyển đổi](outputs/charts/05_conversion_decomposition.png)

| Chiến dịch | Tổng tăng tỷ lệ mua | Từ thêm giỏ nhiều hơn | Từ giỏ đến mua tốt hơn | Tỷ trọng từ thêm giỏ |
|---|---:|---:|---:|---:|
| Email thường | +3,18 điểm % | +1,28 | +1,90 | 40,2% |
| Email cá nhân hóa | +7,16 điểm % | +1,79 | +5,37 | 24,9% |
| Quảng cáo MXH trả phí | +4,94 điểm % | +1,68 | +3,26 | 34,0% |
| Giảm giá 10% | +7,42 điểm % | +1,68 | +5,74 | 22,7% |

**Ví dụ email cá nhân hóa.** Trong tổng chênh lệch quan sát **7,16 điểm phần trăm**, **1,79 điểm** gắn với tỷ lệ thêm giỏ cao hơn và **5,37 điểm** gắn với tỷ lệ mua cao hơn trong nhóm có giỏ. Qua bốn chiến dịch, thành phần sau chiếm **60–77%** theo cách phân rã này. Chiến dịch có thể làm thay đổi ai vào nhóm có giỏ, nên các nhóm có giỏ không còn là cùng một tập khách để so sánh trực tiếp. Phân rã giúp xác định chặng nên khảo sát thêm. Ước lượng tác động lên tỷ lệ mua trên toàn mẫu nằm ở mục 5.5.

**Liên hệ với giả thuyết:** Phân rã giúp diễn giải chênh lệch tỷ lệ mua liên quan đến H3. Kết luận kiểm định H3 dựa trên mô hình toàn mẫu ở mục 5.5.

### 5.7 Hiệu quả kinh tế mô tả

Bảng này tính trung bình trực tiếp trong từng nhóm chiến dịch. Chẳng hạn, lợi nhuận ròng tăng thêm là lợi nhuận trung bình mỗi khách của chiến dịch trừ đi lợi nhuận trung bình mỗi khách ở nhóm đối chứng. Phần 5.4 ước lượng chênh lệch bằng hồi quy OLS có biến kiểm soát, nên hai cách tính có thể cho kết quả hơi khác nhau.

![Chi phí và lợi nhuận ròng tăng thêm](outputs/charts/06_economics.png)

| Chiến dịch | Chi phí/khách | Lợi nhuận ròng tăng thêm | ROMI | Doanh thu 90 ngày tăng thêm | Doanh thu tăng thêm/£1 chi phí |
|---|---:|---:|---:|---:|---:|
| Email cá nhân hóa | £0,07 | **£2,59** | **38,0** | **£4,57** | **65,2** |
| Email thường | £0,04 | £0,58 | 15,5 | £1,50 | 37,6 |
| Giảm giá 10% | £0,08 | £0,70 | 9,8 | £1,32 | 16,5 |
| Quảng cáo MXH trả phí | £0,68 | £0,83 | 2,2 | £2,19 | 3,2 |

**Ví dụ cách đọc ROMI.** Email cá nhân hóa tạo khoảng **£2,66 lợi nhuận tăng thêm trước chi phí tiếp thị** và tốn **£0,07** mỗi khách. Tỷ số là **38,0 lần**. Sau chi phí, lợi nhuận tăng thêm còn khoảng **£2,59/khách**. Mẫu số nhỏ làm ROMI cao, nên cần đọc tỷ số cùng mức lợi nhuận bằng tiền. Theo định nghĩa của dự án, ROMI bằng 1 là hòa vốn.

Email cá nhân hóa dẫn đầu về lợi nhuận ròng tăng thêm, ROMI và doanh thu 90 ngày tăng thêm theo thống kê mô tả. Giảm giá 10% có mức tăng tỷ lệ mua ước lượng cao hơn một chút ở Bước 6, nhưng lợi nhuận ròng tăng thêm quan sát thấp hơn (**£0,70/khách**). Quảng cáo MXH có doanh thu 90 ngày tăng thêm mô tả **£2,19/khách**, với chi phí **£0,68/khách**. Việc so sánh chi phí và lợi nhuận giải thích vì sao xếp hạng theo tỷ lệ mua có thể khác xếp hạng theo hiệu quả kinh tế.

**Liên hệ với giả thuyết:** Lợi nhuận tăng thêm quan sát cùng hướng với H3. Bằng chứng kiểm định nằm ở mục 5.5. ROMI bổ sung góc nhìn về chi phí cho quyết định triển khai.

#### Hiệu quả kinh tế theo phân khúc RFM

Trong từng phân khúc, chênh lệch được tính bằng trung bình của chiến dịch trừ trung bình của nhóm đối chứng cùng phân khúc. Bảng trình bày chiến dịch có chênh lệch quan sát cao nhất trong bốn chiến dịch cho từng chỉ tiêu. Số khách là tổng số khách trong phân khúc.

| Phân khúc | Số khách | Dẫn đầu về lợi nhuận ròng | Chênh lệch (£/khách) | Dẫn đầu về doanh thu 90 ngày | Chênh lệch (£/khách) |
|---|---:|---|---:|---|---:|
| Potential loyalist | 2.430 | Email cá nhân hóa | +1,61 | Email cá nhân hóa | +4,19 |
| At risk | 1.897 | Email cá nhân hóa | +2,36 | Quảng cáo MXH trả phí | +4,31 |
| Hibernating | 1.729 | Email cá nhân hóa | +3,70 | Email cá nhân hóa | +8,07 |
| Need attention | 1.251 | Email cá nhân hóa | +2,03 | Email cá nhân hóa | −3,60 |
| Champions | 1.002 | Email cá nhân hóa | +4,11 | Email cá nhân hóa | +11,69 |
| Never purchased | 886 | Email cá nhân hóa | +3,12 | Email thường | +7,52 |
| Loyal | 805 | Email thường | +3,80 | Giảm giá 10% | +6,64 |

Email cá nhân hóa đứng đầu về lợi nhuận ròng ở 6/7 phân khúc và về doanh thu 90 ngày ở 4/7 phân khúc. Riêng nhóm Loyal, email thường dẫn đầu về lợi nhuận ròng, còn giảm giá 10% dẫn đầu về doanh thu 90 ngày. Ở nhóm Need attention, doanh thu 90 ngày của cả bốn chiến dịch đều thấp hơn đối chứng. Email cá nhân hóa có mức chênh lệch âm nhỏ nhất, −£3,60/khách.

Bảng trình bày kết quả mô tả. Kiểm định Wald ở mục 5.8 xét lợi nhuận ròng và chuyển đổi. Xem [chênh lệch lợi nhuận ròng](outputs/07_effect_by_rfm_segment.csv), [chênh lệch doanh thu 90 ngày](outputs/06_rfm_revenue_90d.csv) và [tỷ lệ bỏ giỏ nền](outputs/07_rfm_segments.csv) theo phân khúc.

### 5.8 Tác động theo nhóm khách

Tám kiểm định tương tác được thực hiện cho hai kết quả (lợi nhuận và chuyển đổi) với bốn biến phân nhóm. Không kiểm định nào có ý nghĩa sau Holm.

Trong mô hình tương tác với RFM, trạng thái khách chưa từng mua đã được thể hiện bằng phân khúc `Never purchased`. Bỏ biến `new_customer` khỏi riêng công thức này để tránh hai cột chứa cùng thông tin.

| Nhóm con | p Holm cho lợi nhuận | p Holm cho chuyển đổi | Có bằng chứng khác biệt tác động? |
|---|---:|---:|:---:|
| Thiết bị | 0,361 | 0,494 | Không |
| Hạng thành viên | 1,000 | 1,000 | Không |
| Khách mới/cũ | 1,000 | 1,000 | Không |
| Phân khúc RFM | 1,000 | 1,000 | Không |

**Cách đọc tương tác.** Bước 8 kiểm tra liệu chênh lệch giữa chiến dịch và đối chứng có thay đổi theo nhóm khách hay không. Thiết bị có p Holm thấp nhất đối với lợi nhuận (**0,361**), vẫn cao hơn ngưỡng 5%. Dữ liệu chưa ủng hộ H4. Các nhóm nhỏ có thể cho ước lượng kém chính xác, nên kết quả chưa đủ để khẳng định hiệu quả giống nhau ở mọi nhóm.

**Kết luận giả thuyết:** **H4 chưa được ủng hộ.** Chưa bác bỏ H₀ rằng các hệ số tương tác giữa chiến dịch và biến phân nhóm đều bằng 0 đối với lợi nhuận, xét riêng từng biến trong bốn biến đã kiểm định.

Email thường đứng đầu về lợi nhuận ròng quan sát trong nhóm Loyal (mục 5.7). Kiểm định tương tác chiến dịch × RFM chưa cung cấp đủ bằng chứng để chọn email thường riêng cho nhóm này.

### 5.9 Đánh giá phương án chọn chiến dịch

Trong mỗi lần chia, khoảng một nửa mẫu được dùng để chọn chiến dịch tốt nhất chung và học quy tắc theo nhóm. Mỗi chiến dịch chỉ đủ điều kiện được chọn trong một nhóm khi có ít nhất **20 khách huấn luyện** ở tổ hợp nhóm × chiến dịch. Nhóm thiếu dữ liệu dùng chiến dịch tốt nhất chung. Điểm RFM của tập giữ lại được tính theo phân phối hồ sơ của tập huấn luyện. Các đặc điểm dùng để nhắm đối tượng cần có sẵn khi phân chiến dịch.

Hai quy tắc được so sánh bằng IPW trên cùng tập giữ lại ở mỗi lần chia, với xác suất gán chiến dịch ước tính từ tỷ trọng các nhóm ngẫu nhiên trong dữ liệu. Qua 200 lần chia, email cá nhân hóa luôn được chọn làm phương án chung. Giá trị ngoài mẫu trung bình của phương án này là **£5,12/khách**.

| Tiêu chí nhắm | Lợi nhuận quy tắc | Chênh lệch trung bình | Khoảng phân vị 2,5–97,5% của chênh lệch | Tỷ lệ lần quy tắc thắng |
|---|---:|---:|---:|---:|
| Khách mới/cũ | £5,10 | −£0,03 | −£0,56 đến £0,00 | 0% |
| Thiết bị | £4,95 | −£0,17 | −£1,50 đến £0,03 | 7% |
| Hạng thành viên | £4,91 | −£0,21 | −£1,29 đến £0,04 | 5% |
| RFM | £4,74 | −£0,39 | −£1,33 đến £0,15 | 16,5% |

Cả bốn quy tắc phân nhóm đều có lợi nhuận ngoài mẫu trung bình thấp hơn phương án chung. Khoảng phân vị cho thấy mức dao động khi đổi cách chia. Các lần chia dùng lại cùng bộ dữ liệu, vì vậy các phân vị này không có ý nghĩa như khoảng tin cậy 95% cho hiệu quả ngoài bộ dữ liệu. Ngưỡng 20 khách là quy tắc thực hành được đặt cho lần phân tích này. Xem [kết quả IPW](outputs/09_targeting.csv).

**Ví dụ với RFM.** Trên toàn mẫu, email thường có lợi nhuận trung bình cao nhất trong nhóm Loyal, nên đây là một ứng viên để kiểm tra. Khi quy tắc RFM được học trên tập huấn luyện rồi đánh giá trên tập giữ lại, lợi nhuận trung bình là **£4,74/khách**, thấp hơn **£0,39/khách** so với phương án chung. Quy tắc này thắng ở **16,5%** lần chia. Kết quả minh họa vì sao một chiến dịch đứng đầu trong một phân khúc trên dữ liệu quan sát vẫn cần được kiểm tra ngoài mẫu trước khi dùng để nhắm khách.

**Liên hệ với giả thuyết:** H4 được kiểm định bằng tương tác ở mục 5.8. Phần IPW trả lời câu hỏi ra quyết định riêng là quy tắc nhắm theo nhóm có tạo nhiều lợi nhuận hơn phương án chung trên dữ liệu giữ lại hay không.

---

## 6. Thảo luận, kết luận và khuyến nghị

### 6.1 Đối chiếu giả thuyết

| Giả thuyết | Bằng chứng chính | Kết luận trong dữ liệu NovaRetail |
|---|---|---|
| H1 — Khác biệt theo hạng thành viên hoặc RFM | Trong 459 khách đối chứng có giỏ, p Holm lần lượt là 0,082 và 0,494 | Chưa được ủng hộ ở mức 5% |
| H2 — Liên hệ chung của hạng thành viên sau điều chỉnh | Kiểm định tỷ số hợp lý bổ sung, χ²(3) = 8,71, p thô = 0,033 | Có tín hiệu khám phá ở cấp toàn biến. Chưa xác nhận hạng cụ thể khác Bronze |
| H3 — Ít nhất một chiến dịch tăng tỷ lệ mua hoặc lợi nhuận ròng | Cả bốn chiến dịch tăng tỷ lệ mua. Email cá nhân hóa tăng thêm 2,59 £ lợi nhuận ròng/khách. Cả năm kết quả đạt ngưỡng Holm chung cho tám so sánh | Được ủng hộ |
| H4 — Tác động lên lợi nhuận khác theo nhóm | p Holm nhỏ nhất của bốn kiểm định tương tác về lợi nhuận = 0,361 | Chưa được ủng hộ ở mức 5% |

### 6.2 Thảo luận kết quả

**Hành vi qua hai chặng của phễu.** Có 1.622 phiên đã thêm giỏ nhưng không mua. Phân rã cho thấy phần lớn chênh lệch tỷ lệ mua giữa chiến dịch và đối chứng gắn với tỷ lệ hoàn tất mua trong nhóm có giỏ. Trong hai mô hình ở Bước 5, lượt xem sản phẩm và thời lượng phiên cao hơn đi cùng odds thêm giỏ cao hơn và odds không mua thấp hơn trong nhóm có giỏ. Chưa có yếu tố nào có odds cao hơn và đạt ngưỡng Holm 5% ở cả hai mô hình. Do hai mô hình dùng mẫu và biến mục tiêu khác nhau, kết quả giúp đọc hướng liên hệ ở từng chặng. Cần chuỗi sự kiện sau thêm giỏ để xác định khách dừng trước checkout, ở bước giao hàng hay thanh toán.

**Từ tác động chiến dịch đến quyết định kinh tế.** Email cá nhân hóa vừa tạo thêm lượt mua vừa cho lợi nhuận tăng thêm cao nhất trong dữ liệu mô phỏng. Giảm giá 10% có hệ số tăng tỷ lệ mua cao nhất so với đối chứng, nhưng chỉ email cá nhân hóa đạt ngưỡng Holm ở cả lợi nhuận ròng và doanh thu 90 ngày. Bước 6 cho biết kết quả tăng bao nhiêu trên mỗi khách được phân nhóm, Bước 7 đặt mức tăng đó cạnh chi phí và Bước 9 kiểm tra chính sách chọn chiến dịch bằng lợi nhuận trên tập giữ lại.

**Từ phân khúc mô tả đến nhắm chiến dịch.** Một nhóm có tỷ lệ bỏ giỏ nền cao có thể đáng được khảo sát thêm, nhưng riêng tỷ lệ đó chưa cho biết nhóm phản ứng khác với chiến dịch nào. Bước 8 tìm bằng chứng khác biệt tác động, còn Bước 9 đo trực tiếp giá trị của quy tắc chọn chiến dịch. Cả hai kết quả hiện cùng nghiêng về phương án email cá nhân hóa chung trong số những chính sách đã thử. Bước 9 quyết định trước phiên. Can thiệp nhắc giỏ sau khi khách đã thêm giỏ là một quyết định khác, cần dữ liệu và thử nghiệm riêng.

### 6.3 Kết luận và hướng áp dụng

Trong kịch bản mô phỏng, **email cá nhân hóa là phương án chung có căn cứ nhất** khi mục tiêu là tối đa hóa lợi nhuận ròng bình quân. Các quy tắc theo hạng thành viên, thiết bị, khách mới/cũ và RFM chưa cải thiện mức lợi nhuận ngoài mẫu trung bình so với phương án này.

Nếu áp dụng trong thực tế, cần thử nghiệm lại trên khách thật và theo dõi đồng thời tỷ lệ thêm giỏ, tỷ lệ mua, lợi nhuận ròng và doanh thu 90 ngày. Nếu mục tiêu là giảm bỏ giỏ sau khi thêm sản phẩm, ưu tiên thu thập log checkout có mã giỏ và timestamp, xác định cửa sổ theo dõi, rồi thử nghiệm phương án nhắc giỏ hoặc thay đổi checkout trên nhóm đủ điều kiện. Kết quả quyết định dựa trên số đơn và lợi nhuận tăng thêm sau chi phí.

---

## 7. Hạn chế

- Dữ liệu hoàn toàn tổng hợp; các quan hệ được thiết kế phục vụ giảng dạy và không đại diện thị trường thật.
- Mỗi khách chỉ có một cơ hội chiến dịch, không phản ánh hành trình dài hạn hoặc tiếp xúc đa kênh.
- Phân tích nhóm đối chứng có 459 khách có giỏ. Các bảng Chi-square đã qua kiểm tra tần số kỳ vọng, song các ước lượng logistic theo từng mức vẫn có thể có khoảng tin cậy rộng.
- Ngưỡng đặt tên phân khúc RFM là quy ước của dự án, không phải chuẩn duy nhất.
- `session_duration_min`, `pages_viewed` và `product_views` tổng hợp cả phiên. Nếu dùng mô hình để chấm điểm ngay lúc thêm giỏ, các biến này có thể chứa thông tin chưa có ở thời điểm chấm điểm.
- Các khoảng tin cậy 95% của OR là khoảng chưa hiệu chỉnh nhiều phép thử. Kết luận theo từng hệ số dựa trên p Holm. Kiểm định H2 ở cấp toàn biến là phân tích bổ sung với p thô nên được diễn giải ở mức khám phá.
- IPW có độ biến động và chính sách được giới hạn ở các quy tắc nhóm đơn giản; kết quả không loại trừ mọi phương pháp cá nhân hóa khác.
- Kết quả kinh tế dựa trên giả định chi phí và lợi nhuận của dữ liệu mô phỏng, không phải dự báo tài chính.

### Dữ liệu cần thu thập để phân tích sau khi thêm giỏ

| Câu hỏi | Sự kiện hoặc trường dữ liệu cần có | Quy tắc đo |
|---|---|---|
| Sau bao lâu giỏ chưa mua? | `cart_id`, thời điểm thêm giỏ, thời điểm mua và thời điểm kết thúc quan sát | Ví dụ, đánh dấu giỏ chưa mua sau 24 giờ kể từ lần thêm đầu tiên. Giỏ chưa đủ 24 giờ theo dõi chưa được gán nhãn. |
| Khách dừng ở đâu? | Chuỗi sự kiện bắt đầu checkout, chọn giao hàng, thanh toán và hoàn tất đơn | Đo tỷ lệ rời ở từng bước checkout trên số giỏ đã đi đến bước đó. |
| Món nào bị bỏ lại? | `cart_id`, mã sản phẩm, số lượng thêm hoặc xóa, mã đơn và số lượng mua | Ghép giỏ với đơn để đối chiếu lượng mua theo từng mã sản phẩm. |
| Vì sao khách dừng mua? | Phí giao hàng được hiển thị, trạng thái tồn kho, mã lỗi và phản hồi của khách | Dùng log và phản hồi để xác định giả thuyết. Dùng thử nghiệm có đối chứng để đo tác động của thay đổi cụ thể. |

---

## 8. Khả năng tái lập và kiểm thử

### 8.1 Cấu trúc dự án

```text
cart_abandonment/
├── analysis.py
├── analysis.ipynb
├── test_analysis.py
├── README.md
├── data/
│   ├── NovaRetail_Dataset_v1.0.csv
│   ├── NovaRetail_Data_Dictionary_v1.0.xlsx
│   └── README.md
└── outputs/
    ├── 23 bảng CSV
    ├── charts/ (4 biểu đồ PNG và bản SVG)
    └── summary.txt
```

### 8.2 Lệnh chạy

Từ thư mục `cart_abandonment`:

```powershell
python analysis.py
python -m pytest -q
```

Các thư viện được sử dụng: NumPy, pandas, SciPy, statsmodels, scikit-learn và Matplotlib. Seed cố định của dự án là `20260910`.

### 8.3 Nội dung kiểm thử tự động

`test_analysis.py` gồm ba kiểm thử bao phủ:

- IPW khôi phục đúng trung bình của nhóm chiến dịch trong ví dụ kiểm soát.
- Tổng số khách có giỏ và số khách có giỏ ở đối chứng.
- Xử lý `None` của hạng thành viên.
- Miền giá trị điểm RFM.
- Hai thành phần phân rã cộng đúng bằng tổng tăng chuyển đổi.
- Công thức lợi nhuận và ROMI không trừ chi phí marketing hai lần.
- Phân khúc RFM không thay đổi khi xáo thứ tự dòng.
- Tổng số phiên theo bốn trạng thái đối chiếu số lượng giỏ và mua.
- Chấm điểm RFM cho tập giữ lại theo phân phối của tập huấn luyện.

---

## 9. Danh mục đầu ra

| File | Nội dung |
|---|---|
| `02_funnel.csv` | Phễu và tỷ lệ bỏ giỏ theo chiến dịch |
| `02_cart_quantities.csv` | Đối chiếu số lượng thêm giỏ và mua theo chiến dịch |
| `03_baseline_rates.csv` | Tỷ lệ bỏ giỏ nền theo từng mức của biến nhóm |
| `03_chi_square.csv` | Chi-square, Cramér's V, p-value Holm và kiểm tra tần số kỳ vọng |
| `03_adjusted_baseline.csv` | Logistic đa biến trên khách có giỏ thuộc nhóm đối chứng |
| `04_balance.csv` | SMD lớn nhất và kết luận cân bằng |
| `04_smd_full.csv` | SMD đầy đủ của từng biến nền |
| `05_effects.csv` | Tác động điều chỉnh của chiến dịch |
| `05_decomposition.csv` | Phân rã mức tăng tỷ lệ mua |
| `06_economics.csv` | Chỉ tiêu chi phí, lợi nhuận, ROMI và doanh thu |
| `06_rfm_revenue_90d.csv` | Chênh lệch doanh thu 90 ngày mỗi khách so với đối chứng theo phân khúc RFM |
| `07_interactions.csv` | Kiểm định tương tác theo nhóm con |
| `07_effect_by_*.csv` | Chênh lệch lợi nhuận mô tả theo bốn biến nhóm |
| `07_rfm_segments.csv` | Quy mô, bỏ giỏ nền và chênh lệch lợi nhuận mô tả theo RFM |
| `08_add_cart_odds.csv` | Odds ratio của mô hình thêm giỏ trên toàn mẫu |
| `08_logit_odds.csv` | Odds ratio của mô hình không mua trong nhóm đã thêm giỏ |
| `08_cart_stage_comparison.csv` | OR, khoảng tin cậy 95%, p-value Holm và cờ tăng ở cả hai giai đoạn |
| `08_model_performance.csv` | AUC, pseudo-R² và quy mô mẫu mô hình |
| `08_prediction_time.csv` | AUC của hai mô hình dùng bộ biến cả phiên trên tập tháng 10–12 |
| `09_targeting.csv` | Đánh giá IPW ngoài mẫu, phân vị chênh lệch lợi nhuận và tỷ lệ dùng phương án chung khi thiếu dữ liệu |
| `charts/*.{png,svg}` | Bốn biểu đồ về phễu, tác động tài chính, phân rã chuyển đổi và hiệu quả kinh tế |
| `summary.txt` | Toàn bộ bảng kết quả ở dạng văn bản |

---

## 10. Tài liệu tham khảo chính

- Athey, S. & Imbens, G. W. *The Econometrics of Randomized Experiments*. [arXiv:1607.00698](https://arxiv.org/abs/1607.00698v1).
- Austin, P. C. (2009). Balance diagnostics for comparing the distribution of baseline covariates. *Statistics in Medicine*, 28, 3083–3107. [DOI: 10.1002/sim.3697](https://doi.org/10.1002/sim.3697).
- Dudík, M., Langford, J. & Li, L. (2011). Doubly robust policy evaluation and learning. *ICML*. [arXiv:1103.4601](https://arxiv.org/abs/1103.4601).
- Fader, P. S., Hardie, B. G. S. & Lee, K. L. (2005). RFM and CLV: Using iso-value curves for customer base analysis. *Journal of Marketing Research*, 42(4), 415–430.
- Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics*, 6(2), 65–70.
- Kitagawa, T. & Tetenov, A. (2018). Who should be treated? Empirical welfare maximization methods for treatment choice. *Econometrica*, 86(2), 591–616. [DOI: 10.3982/ECTA13288](https://doi.org/10.3982/ECTA13288).
- Kukar-Kinney, M. & Close, A. G. (2010). The determinants of consumers' online shopping cart abandonment. *Journal of the Academy of Marketing Science*, 38, 240–250. [DOI: 10.1007/s11747-009-0141-5](https://doi.org/10.1007/s11747-009-0141-5).
- Lin, W. (2013). Agnostic notes on regression adjustments to experimental data. *Annals of Applied Statistics*, 7(1), 295–318. [DOI: 10.1214/12-AOAS583](https://doi.org/10.1214/12-AOAS583).
- Long, J. S. & Ervin, L. H. (2000). Using heteroscedasticity consistent standard errors in the linear regression model. *The American Statistician*, 54(3), 217–224.
- Wang, R. et al. (2007). Statistics in medicine—reporting of subgroup analyses in clinical trials. *New England Journal of Medicine*, 357, 2189–2194.

---

**Kết luận cuối cùng:** Email cá nhân hóa là lựa chọn tốt nhất trong dữ liệu NovaRetail: tác động chuyển đổi lớn, lợi nhuận tăng thêm cao, chi phí thấp và không có bằng chứng cho thấy chia nhỏ khách hàng tạo thêm giá trị. Kết luận này cần được xác nhận bằng thử nghiệm trên dữ liệu thật trước khi dùng cho quyết định kinh doanh.

Tiền tố số trong tên tệp kết quả được giữ để các liên kết dữ liệu tiếp tục hoạt động. Thứ tự thực hiện theo bảng quy trình và các mục trong notebook.
