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

Không có bằng chứng thống kê rằng hiệu quả chiến dịch khác nhau theo hạng thành viên, thiết bị, trạng thái khách mới/cũ hoặc phân khúc RFM. Đánh giá ngoài mẫu bằng IPW cho thấy bốn quy tắc nhắm theo nhóm có lợi nhuận ước tính trung bình thấp hơn từ **£0,03 đến £0,39/khách** so với phương án dùng email cá nhân hóa cho toàn bộ khách hàng.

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
| **2. Phân tích phễu** | Thống kê khách không thoát nhanh, thêm giỏ, mua và tỷ lệ bỏ giỏ. Đối chiếu số lượng mua và số lượng thêm ở cấp phiên. |
| **3. Phân tích bỏ giỏ nền** | Trong nhóm đối chứng có giỏ, báo cáo cỡ mẫu, tỷ lệ, Chi-square, tần số kỳ vọng, Cramér’s V và p Holm. Dùng logistic đa biến để kiểm tra các mối liên hệ sau điều chỉnh theo hồ sơ. |
| **4. Kiểm tra cân bằng** | Tính chênh lệch trung bình chuẩn hóa (SMD) giữa từng nhóm chiến dịch và nhóm đối chứng. Dùng ngưỡng \|SMD\| < 0,1 để nhận diện mức cân bằng tương đối của các đặc điểm quan sát được. |
| **5. Tác động chiến dịch** | Ước lượng chênh lệch so với đối chứng về tỷ lệ thêm giỏ, tỷ lệ mua, lợi nhuận mỗi khách và doanh thu 90 ngày bằng OLS có biến kiểm soát và sai số chuẩn vững HC3. Hiệu chỉnh Holm theo từng chỉ tiêu. Phân rã **mô tả** chênh lệch tỷ lệ mua. |
| **6. Hiệu quả kinh tế** | Tính chi phí mỗi khách, lợi nhuận tăng thêm sau chi phí tiếp thị và ROMI dựa trên lợi nhuận tăng thêm trước chi phí tiếp thị. |
| **7. Tác động theo nhóm khách** | Dùng kiểm định Wald cho tương tác giữa chiến dịch và hạng thành viên, thiết bị, trạng thái khách mới/cũ hoặc phân khúc RFM. Đánh giá ý nghĩa bằng giá trị *p* sau hiệu chỉnh Holm. |
| **8. Thêm giỏ và không mua trong phiên** | Đối chiếu hai mô hình logistic trên toàn mẫu và trên nhóm có giỏ. Trên giai đoạn giữ lại, so sánh AUC khi chỉ dùng hồ sơ và nhóm chiến dịch với AUC khi có thêm số liệu cả phiên. |
| **9. Đánh giá phương án chọn chiến dịch** | Qua 200 lần chia, học quy tắc và ngưỡng RFM trên tập huấn luyện rồi đánh giá lợi nhuận bằng IPW trên tập giữ lại. Áp dụng ngưỡng cỡ mẫu và báo cáo phân bố chênh lệch qua các lần chia. |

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

Về mặt mô tả, nhóm không có hạng thành viên có tỷ lệ bỏ giỏ cao nhất trong biến này, khoảng 77,0%; nhưng không nên diễn giải đây là khác biệt đã được xác nhận thống kê.

Kiểm tra điều kiện Chi-square cho thấy ô có tần số kỳ vọng thấp nhất là **9,02** và không có ô nào dưới 5 trong chín bảng. Cỡ mẫu và tỷ lệ từng mức được lưu trong [bảng tỷ lệ nền](outputs/03_baseline_rates.csv).

**Kiểm tra đa biến.** Logistic trên cùng 459 khách điều chỉnh đồng thời các đặc điểm hồ sơ trước chiến dịch. Mô hình sử dụng lịch sử mua và chi tiêu thay cho nhãn RFM để tránh đưa cùng một thông tin vào hai dạng. Nguồn giới thiệu có OR **0,502** so với truy cập trực tiếp (KTC 95% **0,230–1,098**, p thô **0,085**). Đây là hệ số có p thô nhỏ nhất. Không hệ số nào đạt ngưỡng Holm 5%. Với mẫu này, các chênh lệch mô tả chưa đủ chính xác để xác nhận một yếu tố nền cụ thể. Xem [kết quả logistic điều chỉnh](outputs/03_adjusted_baseline.csv).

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

Trong phép phân rã này, **60–77% chênh lệch tỷ lệ mua** thuộc thành phần gắn với tỷ lệ mua cao hơn trong nhóm có giỏ. Chiến dịch có thể thay đổi thành phần khách thêm giỏ, nên hai nhóm có giỏ có thể khác nhau. Các thành phần của phép phân rã dùng để mô tả chênh lệch. Ước lượng tác động lên tỷ lệ mua trên toàn mẫu nằm ở mục 5.4.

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

Trong mô hình tương tác với RFM, trạng thái khách chưa từng mua đã được thể hiện bằng phân khúc `Never purchased`. Bỏ biến `new_customer` khỏi riêng công thức này để tránh hai cột chứa cùng thông tin.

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

### 5.8 Thêm giỏ và không mua trong phiên

Hai mô hình logistic dùng cùng bộ biến hồ sơ, nhóm chiến dịch và hành vi tổng hợp trong phiên. OR trên 1 biểu thị odds của kết quả đang xét cao hơn và OR dưới 1 biểu thị odds thấp hơn khi giữ cố định các biến khác. Hai bảng kết quả trình bày đủ 35 hệ số của mỗi mô hình. KTC 95% là khoảng tin cậy chưa hiệu chỉnh nhiều phép thử. Cột p Holm dùng để xác định hệ số đạt ngưỡng 5% trong từng mô hình.

#### 5.8.1 Yếu tố liên quan đến thêm giỏ (`has_cart`)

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

#### 5.8.2 Yếu tố liên quan đến không mua trong phiên (`abandoned`)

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

#### 5.8.3 So sánh hai mô hình

Bảng đối chiếu gồm các hệ số đạt ngưỡng Holm 5% ở ít nhất một mô hình và các hệ số có OR > 1 ở cả hai mô hình. Có thể tải 35 cặp hệ số từ [kết quả đối chiếu hai mô hình](outputs/08_cart_stage_comparison.csv).

| Yếu tố | OR thêm giỏ | p Holm | OR không mua khi có giỏ | p Holm | Kết quả đối chiếu |
|---|---:|---:|---:|---:|---|
| Giảm giá 10% so với đối chứng | 1,0543 | 1,0000 | 0,5970 | 0,0110 | Có tín hiệu giảm không mua |
| Email thường so với đối chứng | 1,0526 | 1,0000 | 1,0135 | 1,0000 | Cùng hướng tăng, chưa đạt ngưỡng |
| Email cá nhân hóa so với đối chứng | 1,0804 | 1,0000 | 0,6275 | 0,0303 | Có tín hiệu giảm không mua |
| Khu vực Wales so với London | 1,0541 | 1,0000 | 1,2743 | 1,0000 | Cùng hướng tăng, chưa đạt ngưỡng |
| Hạng thành viên Gold so với Bronze | 1,4252 | 0,0016 | 0,9078 | 1,0000 | Có tín hiệu tăng thêm giỏ |
| Hạng thành viên Silver so với Bronze | 1,2807 | 0,0116 | 0,8447 | 1,0000 | Có tín hiệu tăng thêm giỏ |
| Thêm 1 lần mua trước đây | 1,0412 | 1,0000 | 1,0035 | 1,0000 | Cùng hướng tăng, chưa đạt ngưỡng |
| Thêm 1 ngày từ lần mua gần nhất | 1,0006 | 1,0000 | 1,0006 | 1,0000 | Cùng hướng tăng, chưa đạt ngưỡng |
| Thêm 1 lượt xem trang sản phẩm | 1,1488 | 0,0002 | 0,8272 | 0,0054 | Tăng thêm giỏ, giảm không mua |
| Thêm 1 phút trong phiên | 1,0762 | < 0,0001 | 0,9413 | 0,0117 | Tăng thêm giỏ, giảm không mua |

Hạng thành viên Gold và Silver có bằng chứng về odds thêm giỏ cao hơn. Giảm giá 10% và email cá nhân hóa có bằng chứng về odds không mua thấp hơn trong nhóm có giỏ. Lượt xem trang sản phẩm và thời lượng phiên là hai biến đạt ngưỡng ở cả hai mô hình, với hướng tăng odds thêm giỏ và giảm odds không mua. Mô hình ở mục 5.4 ước lượng tác động chiến dịch trên toàn mẫu với các biến hồ sơ trước chiến dịch. Kết quả ở đây được điều chỉnh thêm theo hành vi cả phiên, còn mô hình không mua chỉ xét những khách đã có giỏ.

**Chưa có đủ bằng chứng về yếu tố nào đi cùng odds cao hơn ở cả hai giai đoạn.** Bốn hệ số có OR ước lượng trên 1 ở cả hai mô hình là email thường, khu vực Wales, số lần mua trước đây và số ngày kể từ lần mua gần nhất. Cả bốn chưa đạt ngưỡng Holm 5% ở cả hai mô hình. Do hai mô hình có mẫu và kết quả khác nhau, phần đối chiếu tập trung vào hướng liên hệ và độ bất định của từng ước lượng. Để giải thích lý do khách dừng mua, cần dữ liệu sau khi thêm giỏ như bước checkout cuối cùng, mã lỗi thanh toán hoặc phản hồi của khách.

#### 5.8.4 Kiểm tra thời điểm có dữ liệu đầu vào

Trong từng giai đoạn, hai mô hình dự báo được huấn luyện trên tháng 1–9 và đánh giá trên cùng tập tháng 10–12. Bộ biến gọn dùng hồ sơ và nhóm chiến dịch đã gán. Bộ biến cả phiên bổ sung lượt nhấp chiến dịch, lượt xem trang, lượt xem trang sản phẩm và thời lượng phiên.

| Kết quả dự báo | Cỡ mẫu kiểm tra | AUC hồ sơ và nhóm chiến dịch | AUC có số liệu cả phiên |
|---|---:|---:|---:|
| Thêm giỏ | 2.507 | 0,576 | 0,654 |
| Không mua trong nhóm đã có giỏ | 723 | 0,556 | 0,643 |

Khi chỉ dùng hồ sơ và nhóm chiến dịch, khả năng phân biệt còn thấp. Chênh lệch AUC cho thấy số liệu cả phiên cung cấp thêm thông tin về kết quả cuối phiên. Hiệu năng dự báo đúng lúc thêm giỏ cần được kiểm tra lại với log có timestamp để chỉ dùng các sự kiện đã xảy ra tới lúc đó. Xem [bảng kiểm tra theo thời điểm](outputs/08_prediction_time.csv).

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

---

## 6. Kết luận và khuyến nghị

### 6.1 Kết luận

1. Bỏ giỏ là vấn đề đáng kể: 58,2% khách có giỏ không mua; ở nhóm đối chứng là 69,9%.
2. Cả bốn chiến dịch làm tăng thêm giỏ và mua hàng so với đối chứng.
3. Email cá nhân hóa là phương án duy nhất có bằng chứng thống kê rõ ràng về cả lợi nhuận ròng lẫn doanh thu 90 ngày sau hiệu chỉnh nhiều phép thử.
4. Trong phân rã mô tả, phần lớn chênh lệch tỷ lệ mua gắn với tỷ lệ hoàn tất mua trong nhóm có giỏ. Cần log sau thêm giỏ để tìm vị trí và lý do khách dừng mua.
5. Chưa có bằng chứng đáng tin cậy về khác biệt hiệu quả theo thiết bị, hạng thành viên, khách mới/cũ hoặc RFM.
6. Mô hình không mua trong nhóm đã thêm giỏ có AUC 0,556 với hồ sơ và nhóm chiến dịch, và 0,643 khi bổ sung số liệu cả phiên. Hai mô hình logistic giai đoạn chưa xác nhận yếu tố nào có OR trên 1 ở cả hai bước sau hiệu chỉnh Holm.

### 6.2 Khuyến nghị hành động

- **Ưu tiên email cá nhân hóa cho toàn bộ tập khách hàng** trong kịch bản mô phỏng hiện tại.
- Tập trung tối ưu bước hoàn tất mua: nội dung nhắc giỏ, thông điệp cá nhân hóa và giảm ma sát sau khi khách đã thêm giỏ.
- Không triển khai nhắm chiến dịch theo RFM hoặc nhóm nhân khẩu học chỉ dựa trên chênh lệch mô tả.
- Nếu áp dụng ngoài thực tế, chạy A/B test mới với dữ liệu thật, đo đồng thời chuyển đổi, lợi nhuận ròng và doanh thu dài hạn.
- Nếu cần can thiệp sau khi khách thêm giỏ, thu thập timestamp và mã giỏ để nối các sự kiện thêm giỏ, checkout và mua. Chọn trước một cửa sổ theo dõi, ví dụ 24 giờ, rồi đánh giá mô hình bằng các biến có sẵn tại thời điểm can thiệp.

---

## 7. Hạn chế

- Dữ liệu hoàn toàn tổng hợp; các quan hệ được thiết kế phục vụ giảng dạy và không đại diện thị trường thật.
- Mỗi khách chỉ có một cơ hội chiến dịch, không phản ánh hành trình dài hạn hoặc tiếp xúc đa kênh.
- Phân tích nhóm đối chứng có 459 khách có giỏ. Các bảng Chi-square đã qua kiểm tra tần số kỳ vọng, song các ước lượng logistic theo từng mức vẫn có thể có khoảng tin cậy rộng.
- Ngưỡng đặt tên phân khúc RFM là quy ước của dự án, không phải chuẩn duy nhất.
- `session_duration_min`, `pages_viewed` và `product_views` tổng hợp cả phiên. Nếu dùng mô hình để chấm điểm ngay lúc thêm giỏ, các biến này có thể chứa thông tin chưa có ở thời điểm chấm điểm.
- Bảng odds ratio có nhiều hệ số và p-value chưa hiệu chỉnh; các tín hiệu nhân khẩu học chỉ mang tính khám phá.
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
├── test_analysis.py
├── README.md
├── BAO_CAO_PHIEN_LAM_VIEC.md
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
| `02_cart_quantities.csv` | Đối chiếu số lượng thêm giỏ và mua theo chiến dịch |
| `03_baseline_rates.csv` | Tỷ lệ bỏ giỏ nền theo từng mức của biến nhóm |
| `03_chi_square.csv` | Chi-square, Cramér's V, p-value Holm và kiểm tra tần số kỳ vọng |
| `03_adjusted_baseline.csv` | Logistic đa biến trên khách có giỏ thuộc nhóm đối chứng |
| `04_balance.csv` | SMD lớn nhất và kết luận cân bằng |
| `04_smd_full.csv` | SMD đầy đủ của từng biến nền |
| `05_effects.csv` | Tác động điều chỉnh của chiến dịch |
| `05_decomposition.csv` | Phân rã mức tăng tỷ lệ mua |
| `06_economics.csv` | Chỉ tiêu chi phí, lợi nhuận, ROMI và doanh thu |
| `07_interactions.csv` | Kiểm định tương tác theo nhóm con |
| `07_effect_by_*.csv` | Chênh lệch lợi nhuận mô tả theo bốn biến nhóm |
| `07_rfm_segments.csv` | Quy mô, bỏ giỏ nền và chênh lệch lợi nhuận mô tả theo RFM |
| `08_add_cart_odds.csv` | Odds ratio của mô hình thêm giỏ trên toàn mẫu |
| `08_logit_odds.csv` | Odds ratio của mô hình không mua trong nhóm đã thêm giỏ |
| `08_cart_stage_comparison.csv` | OR, khoảng tin cậy 95%, p-value Holm và cờ tăng ở cả hai giai đoạn |
| `08_model_performance.csv` | AUC, pseudo-R² và quy mô mẫu mô hình |
| `08_prediction_time.csv` | AUC theo bộ biến hồ sơ và bộ biến cả phiên trên cùng tập kiểm tra |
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
