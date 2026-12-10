# BÁO CÁO PHÂN TÍCH HÀNH VI BỎ GIỎ HÀNG

**Dự án:** Phân tích hành vi bỏ giỏ hàng và hiệu quả chiến dịch marketing  
**Dữ liệu:** NovaRetail E-Commerce Marketing Analytics Dataset v1.0  
**Quy mô:** 10.000 khách hàng, 30 biến, 5 nhóm chiến dịch  
**Ngày cập nhật báo cáo:** 07/12/2026
**Phạm vi:** Quy trình 9 bước từ chuẩn bị dữ liệu đến đánh giá phương án chọn chiến dịch. Phân khúc RFM được tạo ở bước 1 và dùng trong các phân tích theo nhóm khách.

> **Lưu ý quan trọng:** NovaRetail là dữ liệu tổng hợp phục vụ giảng dạy. Mọi kết quả trong báo cáo chỉ minh họa phương pháp phân tích, không phải bằng chứng về khách hàng hoặc thị trường thực tế.

---

## 1. Tóm tắt điều hành

Phân tích cho thấy 2.789/10.000 khách hàng đã thêm sản phẩm vào giỏ; trong số đó 1.622 khách không hoàn tất mua hàng, tương ứng tỷ lệ bỏ giỏ chung **58,2%**. Nhóm đối chứng có tỷ lệ bỏ giỏ **69,9%**, cao hơn cả bốn nhóm được triển khai chiến dịch.

Tất cả chiến dịch đều làm tăng có ý nghĩa thống kê tỷ lệ thêm giỏ và tỷ lệ mua so với đối chứng sau khi hiệu chỉnh Holm. Tuy nhiên, xét chỉ tiêu tài chính đã điều chỉnh theo hồ sơ khách hàng, chỉ **email cá nhân hóa** tạo ra mức tăng lợi nhuận ròng và doanh thu 90 ngày có ý nghĩa thống kê:

- Tăng tỷ lệ thêm giỏ: **5,9 điểm phần trăm**.
- Tăng tỷ lệ mua: **7,2 điểm phần trăm**.
- Tăng lợi nhuận ròng: **£2,59/khách**; KTC 95%: **£1,76–£3,42**.
- Tăng doanh thu 90 ngày: **£4,60/khách**; KTC 95%: **£2,08–£7,12**.
- Chi phí bình quân: **£0,07/khách**; ROMI mô tả: **38,0 lần** theo định nghĩa của dự án.

Không có bằng chứng thống kê rằng hiệu quả chiến dịch khác nhau theo hạng thành viên, thiết bị, trạng thái khách mới/cũ hoặc phân khúc RFM. Đánh giá chính sách ngoài mẫu bằng IPW cũng cho thấy các quy tắc nhắm mục tiêu theo nhóm làm giảm lợi nhuận ước tính từ **£0,03 đến £0,34/khách** so với áp dụng email cá nhân hóa cho toàn bộ khách hàng.

**Khuyến nghị chính:** Trong phạm vi bộ dữ liệu này, chọn **email cá nhân hóa cho toàn bộ khách hàng**. Chưa nên triển khai quy tắc phân chiến dịch theo nhóm con khi chưa có bằng chứng về tương tác và chưa xác nhận kết quả trên dữ liệu thực tế.

---

## 2. Mục tiêu và câu hỏi phân tích

Dự án trả lời sáu câu hỏi chính:

1. Phễu từ tiếp cận đến mua hàng và tỷ lệ bỏ giỏ của từng chiến dịch là bao nhiêu?
2. Đặc điểm khách hàng nào liên quan đến tỷ lệ bỏ giỏ nền trong nhóm đối chứng?
3. Việc phân bổ khách hàng vào các nhóm chiến dịch có cân bằng không?
4. Mỗi chiến dịch tác động thế nào đến thêm giỏ, mua hàng, lợi nhuận và doanh thu 90 ngày?
5. Có thể dự báo khách có nguy cơ bỏ giỏ và tìm được nhóm khách phản ứng khác biệt hay không?
6. Nhắm chiến dịch theo thiết bị, hạng thành viên, khách mới/cũ hoặc RFM có tốt hơn một chiến dịch chung không?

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

- **Có giỏ:** `cart_additions > 0`.
- **Bỏ giỏ:** có giỏ nhưng `converted = 0`.
- **Tỷ lệ bỏ giỏ:** số khách bỏ giỏ chia cho số khách có giỏ, không chia cho toàn bộ khách tiếp cận.
- **Khách mới:** `days_since_last_purchase = 999`; khi mô hình hóa, giá trị recency của nhóm này được đưa về 0 và được nhận diện bằng biến riêng `new_customer`.
- **Lợi nhuận trước chi phí marketing:** `gross_profit_gbp + marketing_cost_gbp`.
- **ROMI của dự án:** lợi nhuận tăng thêm trước chi phí marketing chia cho chi phí marketing; theo cách định nghĩa này, mức hòa vốn là 1.

### 3.4 Kiểm soát chất lượng dữ liệu

Quy trình giữ `None` trong `loyalty_tier` làm nhãn cho nhóm khách không có hạng thành viên. Ô trống ở `satisfaction_score` được đọc thành giá trị thiếu. Ngày được đọc theo định dạng ngày/tháng/năm. Mã kiểm tra rằng mọi khách mua hàng đều đã thêm giỏ.

### 3.5 Tạo phân khúc RFM

Ở bước chuẩn bị dữ liệu, khách đã từng mua được chấm điểm từ 1 đến 5 theo thời gian kể từ lần mua gần nhất (R), số lần mua trước đây (F) và chi tiêu lịch sử (M). Mã dùng xếp hạng phần trăm để những khách có cùng giá trị nhận cùng điểm, kể cả khi đổi thứ tự dòng. Khách có mã `999` được gán nhãn `Never purchased` và nằm ngoài bước chấm điểm. Nhãn `rfm_segment` sau đó được dùng ở các bước 3, 7 và 9.

---

## 4. Phương pháp nghiên cứu

| Bước | Phương pháp |
| --- | --- |
| **1. Chuẩn bị dữ liệu** | Xử lý ngày tháng và mã `999`, giữ nhãn `None`, tạo biến phân tích và phân khúc RFM. |
| **2. Phân tích phễu** | Thống kê khách không thoát nhanh, thêm giỏ, mua và tỷ lệ bỏ giỏ trên toàn bộ mẫu và theo chiến dịch. |
| **3. Phân tích bỏ giỏ nền** | Trong nhóm đối chứng, so sánh tỷ lệ bỏ giỏ của khách đã thêm giỏ theo đặc điểm khách hàng bằng kiểm định Chi-square, Cramér’s V và hiệu chỉnh Holm. |
| **4. Kiểm tra cân bằng** | Tính chênh lệch trung bình chuẩn hóa (SMD) giữa từng nhóm chiến dịch và nhóm đối chứng. Dùng ngưỡng \|SMD\| < 0,1 để nhận diện mức cân bằng tương đối của các đặc điểm quan sát được. |
| **5. Tác động chiến dịch** | Ước lượng chênh lệch so với đối chứng về tỷ lệ thêm giỏ, tỷ lệ mua, lợi nhuận mỗi khách và doanh thu 90 ngày bằng OLS có biến kiểm soát và sai số chuẩn vững HC3. Hiệu chỉnh Holm theo từng chỉ tiêu. Phân rã **mô tả** chênh lệch tỷ lệ mua. |
| **6. Hiệu quả kinh tế** | Tính chi phí mỗi khách, lợi nhuận tăng thêm sau chi phí tiếp thị và ROMI dựa trên lợi nhuận tăng thêm trước chi phí tiếp thị. |
| **7. Tác động theo nhóm khách** | Dùng kiểm định Wald cho tương tác giữa chiến dịch và hạng thành viên, thiết bị, trạng thái khách mới/cũ hoặc phân khúc RFM. Đánh giá ý nghĩa bằng giá trị *p* sau hiệu chỉnh Holm. |
| **8. Mô hình bỏ giỏ** | Dùng hồi quy logistic trên khách đã thêm giỏ, với đặc điểm khách hàng, chiến dịch và hành vi trong phiên. Đánh giá AUC qua kiểm định chéo và kiểm tra trên giai đoạn sau. |
| **9. Đánh giá phương án chọn chiến dịch** | Qua 200 lần chia ngẫu nhiên, chọn các phương án trên một phần mẫu và dùng trọng số nghịch đảo xác suất phân bổ (IPW) trên phần giữ lại để so sánh lợi nhuận ước tính giữa chọn chiến dịch theo nhóm và áp dụng một chiến dịch tốt nhất cho tất cả. |

Các mô hình tác động kiểm soát khu vực, nhóm tuổi, thiết bị, nguồn truy cập, hạng thành viên, danh mục yêu thích, thâm niên khách hàng, số lần mua trước đây, recency, trạng thái khách mới và chi tiêu lịch sử. Mô hình bỏ giỏ bổ sung hành vi có sẵn trong phiên nhưng loại bỏ toàn bộ biến sau mua và kết quả 90 ngày.

Bước 1 được trình bày ở mục 3.3–3.5. Kết quả bước 5 gồm hai phần, ước lượng tác động ở mục 5.4 và phân rã mô tả ở mục 5.5.

---

## 5. Kết quả phân tích

### 5.1 Phễu chuyển đổi và bỏ giỏ

![Phễu chuyển đổi tổng thể: 10.000 khách, 6.614 không thoát, 2.789 có giỏ và 1.167 mua hàng](outputs/charts/02_funnel.png)

| Nhóm | Khách | Không thoát | Có giỏ | Mua | Bỏ giỏ | Tỷ lệ bỏ giỏ |
|---|---:|---:|---:|---:|---:|---:|
| Đối chứng | 1.947 | 1.188 | 459 | 138 | 321 | 69,9% |
| Email thường | 1.947 | 1.271 | 542 | 200 | 342 | 63,1% |
| Email cá nhân hóa | 2.050 | 1.408 | 605 | 292 | 313 | 51,7% |
| Quảng cáo MXH trả phí | 2.078 | 1.390 | 606 | 250 | 356 | 58,7% |
| Giảm giá 10% | 1.978 | 1.357 | 577 | 287 | 290 | 50,3% |
| **Tổng** | **10.000** | **6.614** | **2.789** | **1.167** | **1.622** | **58,2%** |

Hai nhóm có tỷ lệ bỏ giỏ mô tả thấp nhất là giảm giá 10% và email cá nhân hóa. Tuy nhiên, tỷ lệ này chỉ được tính trên những người đã có giỏ; đánh giá nhân quả của chiến dịch cần dựa thêm vào tỷ lệ thêm giỏ, tỷ lệ mua và mô hình tác động ở phần 5.4.

### 5.2 Tỷ lệ bỏ giỏ nền theo nhóm khách

Phân tích được giới hạn ở 459 khách có giỏ thuộc nhóm đối chứng để tránh trộn tác động của chiến dịch vào đặc điểm nền. Không biến nào có liên hệ với bỏ giỏ ở mức 5% sau hiệu chỉnh Holm.

| Biến | Cramér's V | p thô | p sau Holm | Kết luận |
|---|---:|---:|---:|---|
| Hạng thành viên | 0,159 | 0,009 | 0,082 | Chưa có ý nghĩa sau hiệu chỉnh |
| Phân khúc RFM | 0,162 | 0,062 | 0,494 | Không có ý nghĩa |
| Nguồn truy cập | 0,103 | 0,300 | 1,000 | Không có ý nghĩa |
| Tháng | 0,106 | 0,924 | 1,000 | Không có ý nghĩa |
| Các biến còn lại | 0,000–0,092 | 0,427–1,000 | 1,000 | Không có ý nghĩa |

Về mặt mô tả, nhóm không có hạng thành viên có tỷ lệ bỏ giỏ cao nhất trong biến này, khoảng 77,0%; nhưng không nên diễn giải đây là khác biệt đã được xác nhận thống kê.

### 5.3 Kiểm tra cân bằng trước chiến dịch

| Chiến dịch so với đối chứng | \|SMD\| lớn nhất | Đạt ngưỡng < 0,1 |
|---|---:|:---:|
| Email thường | 0,067 | Có |
| Email cá nhân hóa | 0,054 | Có |
| Quảng cáo MXH trả phí | 0,080 | Có |
| Giảm giá 10% | 0,086 | Có |

Tất cả nhóm đều đạt tiêu chuẩn cân bằng đã đặt ra. Kết quả này phù hợp với thiết kế gán chiến dịch ngẫu nhiên và hỗ trợ việc so sánh tác động giữa các nhóm.

### 5.4 Tác động của chiến dịch

Các con số dưới đây là hệ số đã điều chỉnh theo hồ sơ khách hàng. Dấu `✓` biểu thị có ý nghĩa ở mức 5% sau hiệu chỉnh Holm trong từng nhóm chỉ tiêu.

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
| Email cá nhân hóa | **£1,76 đến £3,42** | **<0,001** | **£2,08 đến £7,12** | **0,001** |
| Quảng cáo MXH trả phí | £0,08 đến £1,59 | 0,061 | £0,14 đến £4,30 | 0,110 |
| Giảm giá 10% | £0,12 đến £1,40 | 0,061 | −£0,81 đến £3,70 | 0,340 |

Quảng cáo MXH và giảm giá có khoảng tin cậy lợi nhuận thô không chứa 0, nhưng không còn đạt ngưỡng 5% sau khi hiệu chỉnh nhiều phép thử. Vì vậy, bằng chứng tài chính chắc chắn nhất thuộc về email cá nhân hóa.

### 5.5 Nguồn tạo ra mức tăng chuyển đổi

Mức tăng tỷ lệ mua được tách thành hai thành phần: tăng số khách có giỏ và tăng xác suất mua trong số khách đã có giỏ.

![Nguồn tạo ra mức tăng chuyển đổi](outputs/charts/05_conversion_decomposition.png)

| Chiến dịch | Tổng tăng tỷ lệ mua | Từ thêm giỏ nhiều hơn | Từ giỏ đến mua tốt hơn | Tỷ trọng từ thêm giỏ |
|---|---:|---:|---:|---:|
| Email thường | +3,18 điểm % | +1,28 | +1,90 | 40,2% |
| Email cá nhân hóa | +7,16 điểm % | +1,79 | +5,37 | 24,9% |
| Quảng cáo MXH trả phí | +4,94 điểm % | +1,68 | +3,26 | 34,0% |
| Giảm giá 10% | +7,42 điểm % | +1,68 | +5,74 | 22,7% |

Như vậy, **60–77% mức tăng chuyển đổi đến từ việc khách đã có giỏ hoàn tất mua tốt hơn**, không chỉ từ việc tạo thêm giỏ hàng.

### 5.6 Hiệu quả kinh tế mô tả

Bảng này tính trung bình trực tiếp trong từng nhóm chiến dịch. Chẳng hạn, lợi nhuận ròng tăng thêm là lợi nhuận trung bình mỗi khách của chiến dịch trừ đi lợi nhuận trung bình mỗi khách ở nhóm đối chứng. Phần 5.4 ước lượng chênh lệch bằng hồi quy OLS có biến kiểm soát, nên hai cách tính có thể cho kết quả hơi khác nhau.

![Chi phí và lợi nhuận ròng tăng thêm](outputs/charts/06_economics.png)

| Chiến dịch | Chi phí/khách | Lợi nhuận ròng tăng thêm | ROMI | Doanh thu 90 ngày tăng thêm | Doanh thu tăng thêm/£1 chi phí |
|---|---:|---:|---:|---:|---:|
| Email cá nhân hóa | £0,07 | **£2,59** | **38,0** | **£4,57** | **65,2** |
| Email thường | £0,04 | £0,58 | 15,5 | £1,50 | 37,6 |
| Giảm giá 10% | £0,08 | £0,70 | 9,8 | £1,32 | 16,5 |
| Quảng cáo MXH trả phí | £0,68 | £0,83 | 2,2 | £2,19 | 3,2 |

Email cá nhân hóa vừa có lợi nhuận tăng thêm lớn nhất, vừa có chi phí thấp và hiệu quả doanh thu trên chi phí cao nhất. Quảng cáo MXH có mức lợi nhuận mô tả dương nhưng chi phí cao hơn đáng kể.

### 5.7 Tác động theo nhóm khách

Tám kiểm định tương tác được thực hiện cho hai kết quả (lợi nhuận và chuyển đổi) với bốn biến phân nhóm. Không kiểm định nào có ý nghĩa sau Holm.

| Nhóm con | p Holm cho lợi nhuận | p Holm cho chuyển đổi | Có bằng chứng khác biệt tác động? |
|---|---:|---:|:---:|
| Thiết bị | 0,361 | 0,494 | Không |
| Hạng thành viên | 1,000 | 1,000 | Không |
| Khách mới/cũ | 1,000 | 1,000 | Không |
| Phân khúc RFM | 1,000 | 1,000 | Không |

Các chênh lệch mô tả giữa nhóm con không được dùng để khẳng định nhóm nào “phản ứng tốt hơn”, bởi kiểm định tương tác tổng thể không ủng hộ kết luận đó.

#### Kết quả mô tả theo phân khúc RFM

Các phân khúc được tạo khi chuẩn bị dữ liệu (mục 3.5). Bảng dưới đây kết hợp quy mô từng phân khúc, tỷ lệ bỏ giỏ nền trong nhóm đối chứng và chiến dịch có lợi nhuận trung bình cao nhất trong số bốn chiến dịch.

| Phân khúc | Số khách | Tỷ lệ bỏ giỏ đối chứng | Chiến dịch có lợi nhuận mô tả cao nhất |
|---|---:|---:|---|
| Potential loyalist | 2.430 | 64,2% | Email cá nhân hóa |
| At risk | 1.897 | 65,7% | Email cá nhân hóa |
| Hibernating | 1.729 | 76,0% | Email cá nhân hóa |
| Need attention | 1.251 | 79,6% | Email cá nhân hóa |
| Champions | 1.002 | 59,6% | Email cá nhân hóa |
| Never purchased | 886 | 71,0% | Email cá nhân hóa |
| Loyal | 805 | 82,9% | Email thường |

Email thường có lợi nhuận trung bình cao nhất trong nhóm Loyal. Kiểm định tương tác chiến dịch × RFM chưa cho thấy bằng chứng về khác biệt tác động, nên kết quả mô tả này chưa đủ cơ sở để chọn email thường riêng cho nhóm Loyal.

### 5.8 Mô hình dự báo bỏ giỏ

Mô hình được xây dựng trên 2.789 khách có giỏ, trong đó tỷ lệ bỏ giỏ là 58,2%.

| Chỉ số | Kết quả |
|---|---:|
| AUC kiểm định chéo trung bình | 0,658 |
| Độ lệch chuẩn AUC | 0,020 |
| AUC kiểm tra theo thời gian T10–T12 | 0,643 |
| McFadden pseudo-R² | 0,077 |

Khả năng phân loại ở mức **trung bình**, với kết quả theo thời gian gần kiểm định chéo, cho thấy độ ổn định tương đối nhưng chưa đủ mạnh cho tự động hóa quyết định quan trọng.

Các yếu tố có p < 0,05 trong mô hình logistic:

| Yếu tố | Odds ratio | KTC 95% | Diễn giải có điều kiện trên các biến còn lại |
|---|---:|---:|---|
| Giảm giá 10% | 0,60 | 0,45–0,79 | Odds bỏ giỏ thấp hơn đối chứng |
| Email cá nhân hóa | 0,63 | 0,48–0,83 | Odds bỏ giỏ thấp hơn đối chứng |
| Có nhấp chiến dịch | 0,80 | 0,65–0,98 | Liên hệ với odds bỏ giỏ thấp hơn |
| Mỗi sản phẩm được xem thêm | 0,83 | 0,75–0,91 | Liên hệ với odds bỏ giỏ thấp hơn |
| Mỗi phút phiên tăng thêm | 0,94 | 0,91–0,97 | Liên hệ với odds bỏ giỏ thấp hơn |
| Khu vực Scotland | 0,73 | 0,54–0,98 | Thấp hơn nhóm khu vực tham chiếu |
| Nhóm tuổi 35–44 | 0,71 | 0,55–0,93 | Thấp hơn nhóm tuổi tham chiếu |

Các p-value trong bảng odds ratio không được hiệu chỉnh cho toàn bộ hệ số; các kết quả nhân khẩu học nên được xem là tín hiệu khám phá, không phải kết luận xác nhận.

### 5.9 Đánh giá phương án chọn chiến dịch

Trong mỗi lần chia, khoảng một nửa mẫu được dùng để chọn chiến dịch có lợi nhuận trung bình cao nhất cho từng nhóm và chọn chiến dịch tốt nhất chung cho tất cả. Cả hai phương án được đánh giá bằng IPW trên phần mẫu giữ lại. Qua 200 lần chia, email cá nhân hóa luôn là phương án tốt nhất chung trên phần mẫu dùng để chọn, với lợi nhuận ước tính ngoài mẫu trung bình khoảng **£5,12/khách**.

| Tiêu chí nhắm | Lợi nhuận quy tắc | Chênh lệch so với email cá nhân hóa cho tất cả | Tỷ lệ lần quy tắc thắng |
|---|---:|---:|---:|
| Khách mới/cũ | £5,10 | −£0,03 | 0% |
| Thiết bị | £4,95 | −£0,17 | 7% |
| Hạng thành viên | £4,91 | −£0,21 | 5% |
| RFM | £4,78 | −£0,34 | 27% |

Cả bốn quy tắc phân nhóm đều có lợi nhuận ngoài mẫu trung bình thấp hơn phương án chung. Kết quả này nhất quán với việc kiểm định ở mục 5.7 chưa phát hiện tương tác có ý nghĩa.

---

## 6. Kết luận và khuyến nghị

### 6.1 Kết luận

1. Bỏ giỏ là vấn đề đáng kể: 58,2% khách có giỏ không mua; ở nhóm đối chứng là 69,9%.
2. Cả bốn chiến dịch làm tăng thêm giỏ và mua hàng so với đối chứng.
3. Email cá nhân hóa là phương án duy nhất có bằng chứng thống kê rõ ràng về cả lợi nhuận ròng lẫn doanh thu 90 ngày sau hiệu chỉnh nhiều phép thử.
4. Phần lớn cải thiện chuyển đổi đến từ giai đoạn giỏ → mua, cho thấy thông điệp/ưu đãi hỗ trợ hoàn tất giao dịch quan trọng hơn chỉ tạo thêm giỏ.
5. Chưa có bằng chứng đáng tin cậy về khác biệt hiệu quả theo thiết bị, hạng thành viên, khách mới/cũ hoặc RFM.
6. Mô hình bỏ giỏ có khả năng phân loại trung bình và phù hợp hơn cho xếp hạng/ưu tiên thử nghiệm hơn là quyết định tự động.

### 6.2 Khuyến nghị hành động

- **Ưu tiên email cá nhân hóa cho toàn bộ tập khách hàng** trong kịch bản mô phỏng hiện tại.
- Tập trung tối ưu bước hoàn tất mua: nội dung nhắc giỏ, thông điệp cá nhân hóa và giảm ma sát sau khi khách đã thêm giỏ.
- Không triển khai nhắm chiến dịch theo RFM hoặc nhóm nhân khẩu học chỉ dựa trên chênh lệch mô tả.
- Nếu áp dụng ngoài thực tế, chạy A/B test mới với dữ liệu thật, đo đồng thời chuyển đổi, lợi nhuận ròng và doanh thu dài hạn.
- Dùng mô hình nguy cơ bỏ giỏ để lập danh sách ưu tiên can thiệp, sau đó kiểm chứng uplift thực tế trước khi vận hành ở quy mô lớn.

---

## 7. Hạn chế

- Dữ liệu hoàn toàn tổng hợp; các quan hệ được thiết kế phục vụ giảng dạy và không đại diện thị trường thật.
- Mỗi khách chỉ có một cơ hội chiến dịch, không phản ánh hành trình dài hạn hoặc tiếp xúc đa kênh.
- Phân tích nhóm đối chứng chỉ có 459 khách có giỏ; một số ô chi-square, đặc biệt theo tháng, có thể có tần suất kỳ vọng nhỏ.
- Ngưỡng đặt tên phân khúc RFM là quy ước của dự án, không phải chuẩn duy nhất.
- Chưa xác minh từ tài liệu dữ liệu liệu `session_duration_min` và `pages_viewed` có bao gồm thời gian thanh toán hay không; nếu có, mô hình dự báo có nguy cơ rò rỉ nhẹ thông tin kết quả.
- Bảng odds ratio có nhiều hệ số và p-value chưa hiệu chỉnh; các tín hiệu nhân khẩu học chỉ mang tính khám phá.
- IPW có độ biến động và chính sách được giới hạn ở các quy tắc nhóm đơn giản; kết quả không loại trừ mọi phương pháp cá nhân hóa khác.
- Kết quả kinh tế dựa trên giả định chi phí và lợi nhuận của dữ liệu mô phỏng, không phải dự báo tài chính.

---

## 8. Khả năng tái lập và kiểm thử

### 8.1 Cấu trúc dự án

```text
cart_abandonment/
├── analysis.py
├── test_analysis.py
├── AGENTS.md
├── BAO_CAO_PHIEN_LAM_VIEC.md
├── BAO_CAO_PHAN_TICH_TOAN_DU_AN.md
├── data/
│   ├── NovaRetail_Dataset_v1.0.csv
│   ├── NovaRetail_Data_Dictionary_v1.0.xlsx
│   └── README.md
└── outputs/
    ├── 17 bảng CSV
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

`test_analysis.py` gồm hai kiểm thử bao phủ:

- IPW khôi phục đúng trung bình của nhóm chiến dịch trong ví dụ kiểm soát.
- Tổng số khách có giỏ và số khách có giỏ ở đối chứng.
- Xử lý `None` của hạng thành viên.
- Miền giá trị điểm RFM.
- Hai thành phần phân rã cộng đúng bằng tổng tăng chuyển đổi.
- Công thức lợi nhuận và ROMI không trừ chi phí marketing hai lần.
- Phân khúc RFM không thay đổi khi xáo thứ tự dòng.

Các đầu ra hiện có khớp với số liệu trong báo cáo. Trong phiên cập nhật ngày 07/12/2026, bộ kiểm thử chạy thành công với kết quả `2 passed`.

---

## 9. Danh mục đầu ra

| File | Nội dung |
|---|---|
| `02_funnel.csv` | Phễu và tỷ lệ bỏ giỏ theo chiến dịch |
| `03_baseline_rates.csv` | Tỷ lệ bỏ giỏ nền theo từng mức của biến nhóm |
| `03_chi_square.csv` | Chi-square, Cramér's V và p-value Holm |
| `04_balance.csv` | SMD lớn nhất và kết luận cân bằng |
| `04_smd_full.csv` | SMD đầy đủ của từng biến nền |
| `05_effects.csv` | Tác động điều chỉnh của chiến dịch |
| `05_decomposition.csv` | Phân rã mức tăng tỷ lệ mua |
| `06_economics.csv` | Chỉ tiêu chi phí, lợi nhuận, ROMI và doanh thu |
| `07_interactions.csv` | Kiểm định tương tác theo nhóm con |
| `07_effect_by_*.csv` | Chênh lệch lợi nhuận mô tả theo bốn biến nhóm |
| `07_rfm_segments.csv` | Quy mô, bỏ giỏ nền và chênh lệch lợi nhuận mô tả theo RFM |
| `08_logit_odds.csv` | Odds ratio của mô hình bỏ giỏ |
| `08_model_performance.csv` | AUC, pseudo-R² và quy mô mẫu mô hình |
| `09_targeting.csv` | Đánh giá phương án chọn chiến dịch ngoài mẫu |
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
