# Phân tích hành vi bỏ giỏ hàng – Tổng hợp phiên làm việc

**Đề tài:** Phân tích hành vi bỏ giỏ hàng (cart abandonment) của khách hàng thương mại điện tử – Nhóm 4, ST3
**Dữ liệu:** NovaRetail E-Commerce Marketing Analytics Dataset v1.0 (Salem, 2026), Zenodo, DOI [10.5281/zenodo.23001910](https://doi.org/10.5281/zenodo.23001910), giấy phép CC BY 4.0. Dữ liệu mô phỏng: kết quả chỉ minh họa phương pháp, không phản ánh thị trường thật.

---

## 1. Những gì đã xây dựng

### 1.1 Bộ skill ponytail (GitHub: [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail), MIT)

Ponytail yêu cầu agent viết ít code nhất mà vẫn giải quyết trọn vấn đề: ưu tiên thư viện có sẵn, không thêm tầng trừu tượng thừa, và mỗi logic quan trọng phải có test.

| Skill | Vị trí | Vai trò |
|---|---|---|
| `ponytail` | `.claude/skills/ponytail/SKILL.md` | Quy tắc viết code gọn khi viết và sửa code |
| `ponytail-review` | `.claude/skills/ponytail-review/SKILL.md` | Review một thay đổi (diff) |
| `ponytail-audit` | `.claude/skills/ponytail-audit/SKILL.md` | Review toàn bộ thư mục, xếp hạng phát hiện |

### 1.2 Hai agent

| Agent | File | Nhiệm vụ |
|---|---|---|
| `cart-abandonment-analyst` | `.claude/agents/cart-abandonment-analyst.md` | Viết, sửa, chạy code phân tích theo skill ponytail và 6 quy tắc phương pháp |
| `ponytail-reviewer` | `.claude/agents/ponytail-reviewer.md` | Review chỉ đọc theo ponytail-audit/review; coi lỗi phương pháp thống kê là bug |

**6 quy tắc phương pháp** mà agent phải giữ:
1. Bỏ giỏ = `cart_additions > 0` và `converted = 0`; mẫu số là số khách có giỏ.
2. Tỷ lệ bỏ giỏ nền theo nhóm khách chỉ tính trong nhóm đối chứng.
3. Mô hình bỏ giỏ không dùng biến sau mua và biến 90 ngày.
4. `gross_profit_gbp` đã trừ chi phí marketing, nên phải cộng chi phí trở lại trước khi tính ROMI.
5. Chỉ khẳng định khác biệt theo nhóm con khi kiểm định tương tác có ý nghĩa (sau hiệu chỉnh Holm).
6. Dữ liệu là mô phỏng, nên kết luận chỉ mang tính minh họa.

### 1.3 Code

```
cart_abandonment/
├── analysis.py          # Quy trình phân tích 9 bước
├── test_analysis.py     # các kiểm tra tự động
├── README.md            # báo cáo phân tích toàn dự án
├── data/                # CSV, README, từ điển dữ liệu
└── outputs/             # 1 CSV cho mỗi bảng + summary.txt
```

Chạy phân tích: `python analysis.py`. Chạy test: `python -m pytest -q`. Chỉ dùng các thư viện đã có sẵn (pandas, statsmodels, scikit-learn, scipy), không cài thêm.

| Bước | Hàm | Phương pháp |
|---|---|---|
| 1. Chuẩn bị dữ liệu | `load`, `rfm` | Xử lý ngày, nhãn `None` và mã `999`. Tạo biến phân tích, chấm điểm RFM từ 1 đến 5 cho khách đã từng mua và gán nhãn riêng cho khách chưa từng mua. |
| 2. Phân tích phễu | `funnel` | Thống kê khách không thoát nhanh, thêm giỏ, mua và tỷ lệ bỏ giỏ trên toàn bộ mẫu và theo chiến dịch. |
| 3. Phân tích bỏ giỏ nền | `baseline_subgroups` | Chi-square, Cramér’s V và Holm trên khách có giỏ thuộc nhóm đối chứng. |
| 4. Kiểm tra cân bằng | `balance` | SMD từng chiến dịch so với đối chứng, với ngưỡng \|SMD\| < 0,1. |
| 5. Tác động chiến dịch | `campaign_effects`, `decompose` | OLS có biến kiểm soát và sai số chuẩn HC3. Hiệu chỉnh Holm theo từng chỉ tiêu và phân rã mô tả mức tăng tỷ lệ mua. |
| 6. Hiệu quả kinh tế | `economics` | Chi phí mỗi khách, lợi nhuận ròng tăng thêm, ROMI tính từ lợi nhuận tăng thêm trước chi phí tiếp thị và doanh thu 90 ngày tăng thêm. |
| 7. Tác động theo nhóm khách | `interactions`, `effect_by_level`, `segments` | Kiểm định Wald cho tương tác với hạng thành viên, thiết bị, khách mới/cũ và RFM, có hiệu chỉnh Holm. Tổng hợp chênh lệch lợi nhuận mô tả theo nhóm và tỷ lệ bỏ giỏ nền theo RFM. |
| 8. Mô hình bỏ giỏ | `abandonment_model` | Hồi quy logistic trên khách có giỏ. Đánh giá AUC qua kiểm định chéo 5 phần × 10 lần và trên T10–T12 sau khi huấn luyện bằng T1–T9. |
| 9. Đánh giá phương án chọn chiến dịch | `targeting` | So sánh chọn theo nhóm với chọn một chiến dịch chung. Chọn phương án trên khoảng một nửa mẫu và đánh giá bằng IPW trên mẫu giữ lại, lặp 200 lần. |

---

## 2. Kết quả chính

### 2.1 Phễu và tỷ lệ bỏ giỏ

| Nhóm | Khách | Có giỏ | Mua | Tỷ lệ bỏ giỏ |
|---|---:|---:|---:|---:|
| Đối chứng | 1.947 | 459 | 138 | 69,9% |
| Email thường | 1.947 | 542 | 200 | 63,1% |
| Quảng cáo MXH | 2.078 | 606 | 250 | 58,7% |
| Email cá nhân hóa | 2.050 | 605 | 292 | 51,7% |
| Giảm giá 10% | 1.978 | 577 | 287 | 50,3% |
| **Tổng** | **10.000** | **2.789** | **1.167** | **58,2%** |

### 2.2 Bỏ giỏ nền theo nhóm khách (nhóm đối chứng)
Sau hiệu chỉnh Holm, không biến nào có ý nghĩa. Gần nhất là hạng thành viên (p thô 0,009; sau Holm 0,08; V = 0,16) và phân khúc RFM (p thô 0,06; V = 0,16). Khách không có hạng thành viên bỏ giỏ cao nhất (77%).

### 2.3 Kiểm tra cân bằng
Đạt. |SMD| lớn nhất của mỗi chiến dịch đều dưới 0,1 (từ 0,054 đến 0,086), nên việc gán ngẫu nhiên đáng tin.

### 2.4 Tác động chiến dịch (so với đối chứng)

| Chiến dịch | Tỷ lệ thêm giỏ | Tỷ lệ mua | Lợi nhuận/khách (£) | Doanh thu 90 ngày (£) |
|---|---:|---:|---:|---:|
| Email thường | +4,2 điểm % * | +3,2 điểm % * | +0,59 | +1,48 |
| Email cá nhân hóa | +5,9 điểm % * | +7,2 điểm % * | **+2,59 *** | **+4,60 *** |
| Quảng cáo MXH | +5,5 điểm % * | +4,9 điểm % * | +0,84 | +2,22 |
| Giảm giá 10% | +5,8 điểm % * | +7,6 điểm % * | +0,76 | +1,44 |

\* có ý nghĩa sau hiệu chỉnh Holm (p < 0,05)

**Mức tăng tỷ lệ mua đến từ đâu:** 60–77% đến từ việc **khách có giỏ mua nhiều hơn**, phần còn lại đến từ việc thêm giỏ nhiều hơn.

### 2.5 Hiệu quả kinh tế

| Chiến dịch | Chi phí/khách | Lợi nhuận ròng tăng thêm | ROMI* | Doanh thu 90 ngày tăng thêm / £1 chi phí |
|---|---:|---:|---:|---:|
| Email cá nhân hóa | £0,07 | **£2,59** | **38,0** | 65,2 |
| Quảng cáo MXH | £0,68 | £0,83 | 2,2 | 3,2 |
| Giảm giá 10% | £0,08 | £0,70 | 9,8 | 16,5 |
| Email thường | £0,04 | £0,58 | 15,5 | 37,6 |

\* ROMI = lợi nhuận tăng thêm trước chi phí marketing ÷ chi phí, theo thuyết minh, nên hòa vốn là 1. Sách Marketing Metrics thường trừ chi phí ở tử số (hòa vốn là 0), tức là bằng ROMI ở đây trừ 1.

### 2.6 Tác động theo nhóm khách
Không kiểm định tương tác nào có ý nghĩa, cho cả lợi nhuận lẫn tỷ lệ mua, với 4 biến: hạng thành viên, thiết bị, khách mới/cũ, phân khúc RFM. Theo quy tắc 5, chưa đủ căn cứ để nói nhóm khách nào phản ứng khác.

### 2.7 Mô hình bỏ giỏ (2.789 khách có giỏ)
- AUC qua kiểm định chéo: **0,658 ± 0,020**. AUC khi kiểm tra trên quý 4: **0,643**. Mô hình ổn định, khả năng phân loại ở mức trung bình.
- Các yếu tố gắn với **ít bỏ giỏ hơn**: giảm giá 10% (OR 0,60), email cá nhân hóa (OR 0,63), có nhấp vào chiến dịch (OR 0,80), xem nhiều sản phẩm hơn (OR 0,83 cho mỗi sản phẩm), phiên dài hơn (OR 0,94 cho mỗi phút).

### 2.8 Đánh giá phương án chọn chiến dịch
So với dùng email cá nhân hóa cho tất cả (lợi nhuận/khách khoảng £5,12, ước lượng bằng IPW), chọn chiến dịch theo nhóm khách đều **cho lợi nhuận thấp hơn** (chênh từ −£0,03 đến −£0,34/khách). Kết quả này khớp với việc không có tương tác nào có ý nghĩa.

**Khuyến nghị:** dùng email cá nhân hóa cho toàn bộ khách. Đây là chiến dịch lợi nhuận cao nhất và rẻ.

---

## 3. Review code bằng ponytail-reviewer và các sửa đổi

| # | Mức độ | Phát hiện | Đã sửa |
|---|---|---|---|
| 1 | Phải sửa | Phân khúc RFM phụ thuộc thứ tự dòng trong CSV: xáo dòng thì 956 khách đổi phân khúc | Tính điểm bằng xếp hạng phần trăm, `np.ceil(s.rank(pct=True) * 5)`, để khách có cùng giá trị nhận cùng điểm |
| 2 | Phải sửa | Bảng mô tả hiệu quả theo RFM thiếu kiểm định tương tác đi kèm | Thêm `rfm_segment` vào nhóm biến kiểm định tương tác ở bước 7 |
| 3 | Nên sửa | Test không phát hiện được lỗi ROMI và lỗi RFM | Thêm kiểm tra công thức ROMI và kiểm tra phân khúc giữ nguyên khi xáo dòng |

Reviewer cũng xác nhận các phần sau là đúng: định nghĩa bỏ giỏ và mẫu số, bước 3 chỉ dùng nhóm đối chứng, mô hình không dùng biến sau mua, ROMI không tính chi phí hai lần, phép tách ở bước 5 cộng đúng bằng tổng, bậc tự do kiểm định Wald, và quy trình kiểm định chéo không rò rỉ dữ liệu. Sau khi sửa: test đạt 2/2 và đã chạy lại toàn bộ phân tích.

---

## 4. Cơ sở lý thuyết cho quy trình

| Bước | Tài liệu | Điều tài liệu ủng hộ |
|---|---|---|
| Định nghĩa bỏ giỏ | Kukar-Kinney, M. & Close, A. G. (2010). The determinants of consumers' online shopping cart abandonment. *J. Academy of Marketing Science*, 38, 240–250. DOI [10.1007/s11747-009-0141-5](https://link.springer.com/article/10.1007/s11747-009-0141-5) | Bỏ giỏ là bỏ sản phẩm vào giỏ nhưng không mua trong phiên đó |
| Mức bỏ giỏ tham chiếu | Baymard Institute. [Cart Abandonment Rate](https://baymard.com/lists/cart-abandonment-rate): trung bình 70,22% từ 50 nghiên cứu (2006–2025) | Nhóm đối chứng bỏ giỏ 69,9%, gần đúng mức thực tế |
| Hiệu chỉnh Holm | Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scand. J. Statistics*, 6(2), 65–70 | Kiểm soát sai lầm loại I khi làm nhiều kiểm định, mạnh hơn Bonferroni |
| Kiểm tra cân bằng (SMD < 0,1) | Austin, P. C. (2009). Balance diagnostics… *Statistics in Medicine*, 28, 3083–3107. DOI [10.1002/sim.3697](https://pmc.ncbi.nlm.nih.gov/articles/PMC3472075) | SMD là chỉ số cân bằng chuẩn; ngưỡng 0,1 là quy ước phổ biến (được mượn từ phân tích ghép cặp theo điểm xu hướng) |
| OLS kèm biến kiểm soát + sai số chuẩn vững | Lin, W. (2013). Agnostic notes on regression adjustments to experimental data. *Annals of Applied Statistics*, 7(1), 295–318. DOI [10.1214/12-AOAS583](https://doi.org/10.1214/12-AOAS583) | Thêm biến kiểm soát trong thí nghiệm ngẫu nhiên là hợp lệ khi dùng sai số chuẩn sandwich |
| Phân tích thí nghiệm ngẫu nhiên | Athey, S. & Imbens, G. W. The Econometrics of Randomized Experiments. [arXiv:1607.00698](https://arxiv.org/abs/1607.00698v1) | Khung suy luận cho thí nghiệm ngẫu nhiên và ước lượng hồi quy |
| Sai số chuẩn HC3 | Long, J. S. & Ervin, L. H. (2000). *The American Statistician*, 54(3), 217–224 ([PDF](https://jslsoc.sitehost.iu.edu/files_research/testing_tests/hccm/99TAS.pdf)) | Khuyến nghị HC3, nhất là khi mẫu nhỏ |
| Phân tích nhóm con qua kiểm định tương tác | Wang, R. et al. (2007). Reporting of subgroup analyses in clinical trials. *NEJM*, 357, 2189–2194 ([PDF](https://www.biostat.jhsph.edu/courses/bio622/misc/SubgroupAnalyses_NEJM2007.pdf)) | Khẳng định khác biệt dựa trên kiểm định tương tác, không so p-value từng nhóm |
| RFM | Fader, P. S., Hardie, B. G. S. & Lee, K. L. (2005). RFM and CLV: Using iso-value curves. *J. Marketing Research*, 42(4), 415–430 ([PDF](https://faculty.wharton.upenn.edu/wp-content/uploads/2013/08/fader_et_al_mr_06.pdf)) | RFM là khung phân khúc chuẩn, liên hệ với giá trị vòng đời khách hàng |
| Chọn chiến dịch theo nhóm khách | Kitagawa, T. & Tetenov, A. (2018). Who should be treated? *Econometrica*, 86(2), 591–616. DOI [10.3982/ECTA13288](https://doi.org/10.3982/ECTA13288) | Chọn chính sách tối đa hóa lợi ích trên mẫu, khi biết xác suất gán ngẫu nhiên |
| Đánh giá chính sách bằng IPW | Dudík, M., Langford, J. & Li, L. (2011). Doubly robust policy evaluation and learning. *ICML*. [arXiv:1103.4601](https://www.arxiv.org/abs/1103.4601) | IPW là cách chuẩn để chấm điểm một chính sách trên dữ liệu đã thu |
| Uplift theo lợi nhuận | Gubela, R. M., Lessmann, S. & Jaroszewicz, S. (2020). *EJOR*, 283(2), 647–661 ([RePEc](https://econpapers.repec.org/RePEc:eee:ejores:v:283:y:2020:i:2:p:647-661)) | Chọn đối tượng nhắm theo lợi nhuận tăng thêm, không chỉ theo chuyển đổi |

Có thể bổ sung (chưa tra lại trong phiên này):
- Cramér (1946), *Mathematical Methods of Statistics*: hệ số Cramér's V.
- Hosmer & Lemeshow, *Applied Logistic Regression*: hồi quy logistic.
- Farris et al., *Marketing Metrics*: ROMI.
- Kohavi, Tang & Xu (2020), *Trustworthy Online Controlled Experiments*: thí nghiệm A/B.

---

## 5. Hạn chế và việc cần kiểm tra thêm

- Ngưỡng phân khúc RFM (ví dụ "Champions" là cả R, F, M từ 4 trở lên) do nhóm tự đặt vì thuyết minh không quy định. Nên mô tả rõ trong báo cáo.
- Kiểm định chi-square theo tháng có ô kỳ vọng nhỏ (459 khách chia 12 tháng), nên kém tin cậy.
- Chưa kiểm chứng được `session_duration_min` và `pages_viewed` có tính cả thời gian thanh toán hay không. Nếu có, mô hình bước 8 rò rỉ nhẹ thông tin kết quả.
- Một số trích dẫn mới đối chiếu qua tóm tắt và trang thư mục: ngưỡng 0,1 của Austin, chi tiết khuyến nghị của Wang 2007, năm xuất bản bản Handbook của Athey & Imbens. Cần mở bản gốc trước khi trích nguyên văn.
