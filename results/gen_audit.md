# Generation Audit (`dev.jsonl`)

## [dev_001] (lookup)
**Câu hỏi:** Theo Sổ tay sinh viên CTUT, trường tổ chức xét tốt nghiệp định kỳ vào những tháng nào trong năm?

**Đáp án chuẩn:** Trường tổ chức xét tốt nghiệp định kỳ vào tháng 3, tháng 9 và tháng 12 theo kế hoạch năm học (tùy tình hình thực tế, Hiệu trưởng xem xét quyết định thời điểm xét tốt nghiệp).

**Gold chunks:** `['so_tay_sv_d012_p01']`

**Trả lời mô hình:** Theo Sổ tay sinh viên CTUT, Trường tổ chức xét tốt nghiệp định kỳ vào tháng 3, tháng 9 và tháng 12 theo kế hoạch năm học [so_tay_sv_d012_p01].

**Citations:** `['so_tay_sv_d012_p01']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng các tháng xét tốt nghiệp định kỳ (tháng 3, 9, 12); ý phụ trong ngoặc về Hiệu trưởng không bắt buộc.

---

## [dev_002] (lookup)
**Câu hỏi:** Theo Sổ tay sinh viên CTUT, sinh viên có những điều kiện nào để được xin nghỉ học tạm thời và bảo lưu kết quả?

**Đáp án chuẩn:** Sinh viên được xin nghỉ học tạm thời khi: được điều động vào lực lượng vũ trang; đại diện quốc gia tham dự kỳ thi/giải đấu quốc tế; bị ốm, thai sản, tai nạn phải điều trị dài ngày có xác nhận y tế; hoặc vì lý do cá nhân khác sau khi đã học tối thiểu 01 học kỳ và không thuộc diện xem xét buộc thôi học/kỷ luật.

**Gold chunks:** `['so_tay_sv_d013_p01']`

**Trả lời mô hình:** Theo Sổ tay sinh viên CTUT, sinh viên được xin nghỉ học tạm thời và bảo lưu kết quả đã học trong các trường hợp sau:

* Được điều động vào lực lượng vũ trang [so_tay_sv_d013_p01].
* Được cơ quan có thẩm quyền điều động, đại diện quốc gia tham dự các kỳ thi, giải đấu quốc tế [so_tay_sv_d013_p01].
* Bị ốm, thai sản hoặc tai nạn phải điều trị thời gian dài có chứng nhận của cơ sở khám bệnh, chữa bệnh có thẩm quyền theo quy định của Bộ Y tế [so_tay_sv_d013_p01].
* Vì lý do cá nhân khác nhưng đã phải học tối thiểu 01 học kỳ và không thuộc các trường hợp bị xem xét buộc thôi học hoặc xem xét kỷ luật [so_tay_sv_d013_p01].

**Citations:** `['so_tay_sv_d013_p01']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đầy đủ và chính xác cả 4 trường hợp xin nghỉ học tạm thời và bảo lưu kết quả.

---

## [dev_003] (lookup)
**Câu hỏi:** Quy chế đào tạo trình độ đại học có hiệu lực thi hành từ ngày nào và áp dụng cho những khóa nào?

**Đáp án chuẩn:** Thông tư có hiệu lực thi hành từ ngày 03 tháng 5 năm 2021 và áp dụng đối với các khóa tuyển sinh sau ngày Thông tư có hiệu lực thi hành.

**Gold chunks:** `['tt_01_d002_p01']`

**Trả lời mô hình:** Theo tài liệu, Thông tư quy định về Quy chế đào tạo trình độ đại học (Thông tư có hiệu lực thi hành từ ngày 03 tháng 5 năm 2021) áp dụng đối với các khóa tuyển sinh sau ngày thông tư có hiệu lực thi hành [tt_01_d002_p01].

**Citations:** `['tt_01_d002_p01']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng ngày hiệu lực (03/05/2021) và đối tượng áp dụng là các khóa tuyển sinh sau ngày Thông tư có hiệu lực.

---

## [dev_004] (lookup)
**Câu hỏi:** Đối với đại học những hình thức nào được phép liên kết đào tạo và ngành nào không được liên kết?

**Đáp án chuẩn:** Liên kết đào tạo chỉ thực hiện đối với hình thức vừa làm vừa học. Không thực hiện liên kết đào tạo đối với các ngành thuộc lĩnh vực sức khỏe có cấp chứng chỉ hành nghề.

**Gold chunks:** `['tt_01_d008_p01']`

**Trả lời mô hình:** Theo tài liệu, các hình thức và quy định liên quan đến liên kết đào tạo bao gồm:

* **Các hình thức được phép liên kết đào tạo:**
  * Liên kết đào tạo trình độ đại học theo hình thức **vừa làm vừa học** [tt_03_d001_p34] [tt_01_d008_p01].
  * Liên kết đào tạo với nước ngoài nhằm thực hiện chương trình đào tạo để cấp văn bằng hoặc chứng chỉ [tt_03_d001_p36].

* **Ngành không được liên kết đào tạo:**
  * **Không thực hiện liên kết đào tạo đối với các ngành thuộc lĩnh vực sức khỏe có cấp chứng chỉ hành nghề** [tt_03_d001_p34] [tt_01_d008_p01].

**Citations:** `['tt_03_d001_p34', 'tt_01_d008_p01', 'tt_03_d001_p36']` | **Abstained:** `False`

**Chấm tay:** [] Đúng  [x] Đúng một phần  [ ] Sai

**Lý do:** Trả lời đúng ý vừa làm vừa học và cấm liên kết ngành sức khỏe có CCHN, nhưng bổ sung thêm liên kết nước ngoài từ tt_03_d001_p36 làm rộng hơn phạm vi "chỉ thực hiện đối với hình thức vừa làm vừa học" của đáp án chuẩn.

---

## [dev_005] (lookup)
**Câu hỏi:** Quy chế đào tạo trình độ trung cấp, cao đẳng nhóm ngành đào tạo giáo viên có hiệu lực thi hành từ ngày nào?

**Đáp án chuẩn:** Thông tư có hiệu lực thi hành từ ngày 11 tháng 02 năm 2020.

**Gold chunks:** `['tt_02_d002_p01']`

**Trả lời mô hình:** Quy chế đào tạo trình độ trung cấp, trình độ cao đẳng nhóm ngành đào tạo giáo viên (ban hành kèm theo Thông tư số 24/2019/TT-BGDĐT) có hiệu lực thi hành từ ngày 11 tháng 02 năm 2020 [tt_02_d002_p01] [tt_02_d003_p01].

**Citations:** `['tt_02_d002_p01', 'tt_02_d003_p01']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng ngày hiệu lực 11/02/2020; số hiệu 24/2019/TT-BGDĐT đã đối chiếu có thật trong chunk trích dẫn tt_02_d003_p01.

---

## [dev_006] (lookup)
**Câu hỏi:** Người học trình độ trung cấp, cao đẳng nhóm ngành đào tạo giáo viên sử dụng văn bằng, chứng chỉ giả sẽ bị xử lý thế nào?

**Đáp án chuẩn:** Người học sử dụng văn bằng, chứng chỉ giả sẽ bị buộc thôi học; nếu phát hiện sau khi cấp bằng thì thủ trưởng cơ sở đào tạo thu hồi, hủy bỏ bằng đã cấp.

**Gold chunks:** `['tt_02_d054_p01']`

**Trả lời mô hình:** Người học sử dụng văn bằng, chứng chỉ giả sẽ bị buộc thôi học [tt_02_d054_p01]. Nếu phát hiện sau khi cấp bằng thì thủ trưởng cơ sở đào tạo thu hồi, hủy bỏ bằng đã cấp đối với người vi phạm [tt_02_d054_p01].

**Citations:** `['tt_02_d054_p01']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng hình thức buộc thôi học và thu hồi, hủy bỏ bằng nếu phát hiện sau khi cấp.

---

## [dev_007] (lookup)
**Câu hỏi:** Luật sửa đổi, bổ sung một số điều của Luật Giáo dục đại học được Quốc hội thông qua và có hiệu lực từ ngày nào?

**Đáp án chuẩn:** Luật được Quốc hội khóa XIV thông qua ngày 19 tháng 11 năm 2018 và có hiệu lực thi hành từ ngày 01 tháng 07 năm 2019.

**Gold chunks:** `['tt_03_d003_p01']`

**Trả lời mô hình:** Tài liệu hiện có không cung cấp đủ thông tin để trả lời câu hỏi này.

**Citations:** `[]` | **Abstained:** `True`

**Chấm tay:** [ ] Đúng  [ ] Đúng một phần  [x] Sai

**Lý do:** Mô hình từ chối trả lời dù có đáp án trong tt_03_d003_p01 (19/11/2018 và 01/07/2019).

---

## [dev_008] (lookup)
**Câu hỏi:** Các chức danh giảng viên gồm những chức danh nào và trình độ tối thiểu để giảng dạy đại học là gì?

**Đáp án chuẩn:** Chức danh giảng viên bao gồm trợ giảng, giảng viên, giảng viên chính, phó giáo sư, giáo sư. Trình độ tối thiểu để giảng dạy trình độ đại học là thạc sĩ (trừ chức danh trợ giảng); giảng dạy thạc sĩ, tiến sĩ phải có trình độ tiến sĩ.

**Gold chunks:** `['tt_03_d001_p41']`

**Trả lời mô hình:** Theo tài liệu, các chức danh giảng viên và trình độ tối thiểu được quy định như sau:

* **Các chức danh giảng viên:** bao gồm trợ giảng, giảng viên, giảng viên chính, phó giáo sư, giáo sư [tt_03_d001_p41].
* **Trình độ tối thiểu để giảng dạy trình độ đại học:** là thạc sĩ (trừ chức danh trợ giảng) [tt_03_d001_p41]. Ngoài ra, giảng viên giảng dạy chương trình đại học phải có trình độ thạc sĩ trở lên, còn trợ giảng phải có trình độ đại học trở lên [tt_05_d010_p01].

**Citations:** `['tt_03_d001_p41', 'tt_05_d010_p01']` | **Abstained:** `False`

**Chấm tay:** [X] Đúng  [] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng 5 chức danh và trình độ tối thiểu đại học (thạc sĩ, trừ trợ giảng), có trích dẫn đúng tt_05_d010_p01; còn thiếu ý phụ trong đáp án chuẩn về trình độ tiến sĩ khi giảng dạy thạc sĩ/tiến sĩ.

---

## [dev_009] (lookup)
**Câu hỏi:** Cơ cấu Hội đồng khen thưởng và kỷ luật sinh viên đại học hệ chính quy gồm những ai?

**Đáp án chuẩn:** Chủ tịch Hội đồng là Thủ trưởng hoặc cấp phó của Thủ trưởng; Thường trực là trưởng phòng (ban) công tác chính trị - sinh viên; các ủy viên gồm đại diện khoa, phòng, ban liên quan, Đoàn TNCS Hồ Chí Minh và Hội sinh viên Việt Nam. Đại diện lớp, GVCN, CVHT có thể được mời phát biểu nhưng không có quyền biểu quyết.

**Gold chunks:** `['tt_04_d015_p01']`

**Trả lời mô hình:** Cơ cấu tổ chức của Hội đồng khen thưởng và kỷ luật sinh viên bao gồm:

* **Chủ tịch Hội đồng:** Là Thủ trưởng hoặc cấp phó của Thủ trưởng cơ sở giáo dục đại học [tt_04_d015_p01].
* **Thường trực Hội đồng:** Là trưởng phòng (ban) công tác chính trị - sinh viên [tt_04_d015_p01].
* **Các ủy viên:** Là đại diện các khoa, phòng, ban có liên quan; Đoàn TNCS Hồ Chí Minh, Hội sinh viên Việt Nam của cơ sở giáo dục đại học [tt_04_d015_p01].

Ngoài ra, Hội đồng có thể mời đại diện lớp sinh viên, giảng viên chủ nhiệm, cố vấn học tập tham gia phát biểu ý kiến, đề xuất mức khen thưởng hoặc kỷ luật (nhưng không được quyền biểu quyết) [tt_04_d015_p01].

**Citations:** `['tt_04_d015_p01']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đầy đủ cơ cấu Hội đồng khen thưởng và kỷ luật sinh viên cùng lưu ý không có quyền biểu quyết của thành phần được mời.

---

## [dev_010] (lookup)
**Câu hỏi:** Ban cán sự lớp sinh viên và Ban cán sự lớp học phần khác nhau thế nào về cách hình thành?

**Đáp án chuẩn:** Ban cán sự lớp sinh viên do tập thể sinh viên trong lớp bầu và nhà trường công nhận, nhiệm kỳ theo năm học; còn Ban cán sự lớp học phần do cơ sở giáo dục đại học chỉ định, nhiệm kỳ theo thời gian học của học phần.

**Gold chunks:** `['tt_04_d023_p01', 'tt_04_d024_p01']`

**Trả lời mô hình:** Dựa trên tài liệu được cung cấp, sự khác nhau về cách hình thành giữa Ban cán sự lớp sinh viên và Ban cán sự lớp học phần như sau:

* **Ban cán sự lớp sinh viên:** Gồm lớp trưởng và các lớp phó do **tập thể sinh viên trong lớp bầu**, sau đó được Thủ trưởng cơ sở giáo dục đại học (hoặc trưởng khoa, đơn vị phụ trách công tác sinh viên theo phân cấp) **công nhận** [tt_04_d023_p01]. Nhiệm kỳ theo năm học [tt_04_d023_p01].
* **Ban cán sự lớp học phần:** Gồm lớp trưởng và các lớp phó do **cơ sở giáo dục đại học chỉ định** [tt_04_d024_p01]. Nhiệm kỳ theo thời gian học của học phần [tt_04_d024_p01].

**Citations:** `['tt_04_d023_p01', 'tt_04_d024_p01']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng sự khác nhau giữa Ban cán sự lớp sinh viên (bầu, công nhận, theo năm học) và lớp học phần (chỉ định, theo học phần).

---

## [dev_011] (lookup)
**Câu hỏi:** Thông tư quy định về chuẩn chương trình đào tạo các trình độ giáo dục đại học có áp dụng cho chương trình liên kết với nước ngoài cấp bằng nước ngoài không?

**Đáp án chuẩn:** Không. Thông tư này không quy định đối với các chương trình đào tạo do cơ sở đào tạo nước ngoài cấp bằng tốt nghiệp, bao gồm cả chương trình liên kết với nước ngoài.

**Gold chunks:** `['tt_05_d001_p01']`

**Trả lời mô hình:** Không. Theo tài liệu, Thông tư quy định về chuẩn chương trình đào tạo các trình độ giáo dục đại học không áp dụng đối với các chương trình đào tạo do cơ sở giáo dục nước ngoài cấp bằng tốt nghiệp, bao gồm cả chương trình liên kết với nước ngoài theo quy định về hợp tác, đầu tư nước ngoài trong lĩnh vực giáo dục [tt_05_d001_p01].

**Citations:** `['tt_05_d001_p01']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Trả lời đúng "Không" và nêu đúng phạm vi loại trừ chương trình do nước ngoài cấp bằng.

---

## [dev_012] (lookup)
**Câu hỏi:** Sinh viên thuộc diện hưởng học bổng chính sách hoặc trợ cấp xã hội có được xét học bổng khuyến khích học tập không?

**Đáp án chuẩn:** Có. Nếu đạt kết quả học tập, rèn luyện vào diện được xét thì vẫn được xét, cấp học bổng khuyến khích học tập như những học sinh, sinh viên khác.

**Gold chunks:** `['tt_06_d002_p01']`

**Trả lời mô hình:** Sinh viên thuộc diện hưởng học bổng chính sách, diện trợ cấp xã hội và diện chính sách ưu đãi theo quy định hiện hành nếu đạt kết quả học tập, rèn luyện vào diện được xét, cấp học bổng thì vẫn được xét và cấp học bổng khuyến khích học tập như những sinh viên khác [tt_06_d002_p01] [so_tay_sv_d026_p01].

**Citations:** `['tt_06_d002_p01', 'so_tay_sv_d026_p01']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng là vẫn được xét, cấp học bổng khuyến khích học tập như sinh viên khác nếu đạt điều kiện.

---

## [dev_013] (lookup)
**Câu hỏi:** Theo Nghị định 81/2021/NĐ-CP, những đối tượng nào không phải đóng học phí?

**Đáp án chuẩn:** Gồm học sinh tiểu học trường công lập và người theo học các ngành chuyên môn đặc thù đáp ứng yêu cầu phát triển kinh tế - xã hội, quốc phòng, an ninh theo quy định của Thủ tướng Chính phủ.

**Gold chunks:** `['tt_07_d015_p01']`

**Trả lời mô hình:** Theo tài liệu, các đối tượng không phải đóng học phí bao gồm:

1. Học sinh tiểu học trường công lập [tt_07_d015_p01].
2. Người theo học các ngành chuyên môn đặc thù đáp ứng yêu cầu phát triển kinh tế - xã hội, quốc phòng, an ninh theo quy định của Luật Giáo dục đại học (các ngành chuyên môn đặc thù do Thủ tướng Chính phủ quy định) [tt_07_d015_p01].

**Citations:** `['tt_07_d015_p01']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Liệt kê đúng đủ 2 nhóm đối tượng không phải đóng học phí theo Nghị định 81/2021/NĐ-CP.

---

## [dev_014] (lookup)
**Câu hỏi:** Người học có quyền khiếu nại lên ai nếu thấy việc đánh giá điểm rèn luyện chưa chính xác?

**Đáp án chuẩn:** Người học có quyền khiếu nại lên các phòng, ban chức năng hoặc Hiệu trưởng cơ sở giáo dục đại học; nhà trường có trách nhiệm giải quyết, trả lời theo quy định của pháp luật về khiếu nại.

**Gold chunks:** `['tt_08_d018_p01']`

**Trả lời mô hình:** Người học có quyền khiếu nại lên các phòng, ban chức năng hoặc Hiệu trưởng nếu thấy việc đánh giá kết quả rèn luyện chưa chính xác [tt_08_d018_p01] [so_tay_sv_d043_p01].

**Citations:** `['tt_08_d018_p01', 'so_tay_sv_d043_p01']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng người học có quyền khiếu nại lên các phòng, ban chức năng hoặc Hiệu trưởng.

---

## [dev_015] (numeric_rule)
**Câu hỏi:** Theo Sổ tay sinh viên CTUT, tối đa bao nhiêu phần trăm tổng khối lượng chương trình đào tạo được thực hiện bằng hình thức dạy học trực tuyến?

**Đáp án chuẩn:** Tối đa 30% tổng khối lượng của chương trình đào tạo chính quy và vừa làm vừa học được thực hiện bằng lớp học trực tuyến (trừ trường hợp thiên tai, dịch bệnh, bất khả kháng theo hướng dẫn của Bộ GD&ĐT).

**Gold chunks:** `['so_tay_sv_d006_p03']`

**Trả lời mô hình:** Theo Sổ tay sinh viên CTUT, tối đa 30% tổng khối lượng của chương trình đào tạo chính quy và vừa làm vừa học được thực hiện bằng lớp học trực tuyến [so_tay_sv_d006_p03].

**Citations:** `['so_tay_sv_d006_p03']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng mức tối đa 30% cho cả hệ chính quy và vừa làm vừa học; ý ngoại lệ trong ngoặc không bắt buộc.

---

## [dev_016] (numeric_rule)
**Câu hỏi:** Sinh viên CTUT khóa chuyển tiếp phải đóng học phí chậm nhất bao nhiêu ngày trước khi bắt đầu học kỳ?

**Đáp án chuẩn:** Chậm nhất trước khi bắt đầu học kỳ 03 ngày theo thông báo của trường.

**Gold chunks:** `['so_tay_sv_d005_p02']`

**Trả lời mô hình:** Thời hạn đóng học phí đối với sinh viên khóa chuyển tiếp là chậm nhất trước khi bắt đầu học kỳ 03 ngày [so_tay_sv_d005_p02].

**Citations:** `['so_tay_sv_d005_p02']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng thời hạn chậm nhất trước khi bắt đầu học kỳ 03 ngày.

---

## [dev_017] (numeric_rule)
**Câu hỏi:** Theo Sổ tay sinh viên CTUT, mức học bổng khuyến khích học tập loại Xuất sắc và loại Giỏi bằng bao nhiêu lần mức học bổng loại Khá?

**Đáp án chuẩn:** Dự kiến mức học bổng loại Xuất sắc bằng 1,2 lần mức học bổng loại Khá; loại Giỏi bằng 1,1 lần mức học bổng loại Khá.

**Gold chunks:** `['so_tay_sv_d029_p01']`

**Trả lời mô hình:** Theo Sổ tay sinh viên CTUT, giá trị của các mức học bổng khuyến khích học tập (dự kiến) là:
- Mức học bổng loại Xuất sắc = 1,2 lần mức học bổng loại khá [so_tay_sv_d029_p01].
- Mức học bổng loại Giỏi = 1,1 lần mức học bổng loại khá [so_tay_sv_d029_p01].

**Citations:** `['so_tay_sv_d029_p01']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng mức dự kiến Xuất sắc = 1,2 lần và Giỏi = 1,1 lần loại khá.

---

## [dev_018] (numeric_rule)
**Câu hỏi:** Điểm học phần đại học xếp loại A, B, C, D, F tương ứng với những khoảng điểm số nào trên thang điểm 10?

**Đáp án chuẩn:** A: từ 8,5 đến 10,0; B: từ 7,0 đến 8,4; C: từ 5,5 đến 6,9; D: từ 4,0 đến 5,4; F (không đạt): dưới 4,0. Riêng loại đạt không phân mức P: từ 5,0 trở lên.

**Gold chunks:** `['tt_01_d012_p02']`

**Trả lời mô hình:** Theo tài liệu, điểm học phần theo thang điểm 10 sau khi làm tròn đến hai chữ số thập phân được quy đổi thành điểm chữ như sau:

- **Loại đạt:**
  - **A:** 8,50 - 10 (Giỏi) [tt_02_d033_p02]
  - **B:** 7,00 - 8,49 (Khá) [tt_02_d033_p02]
  - **C:** 5,50 - 6,99 (Trung bình) [tt_02_d033_p02]
  - **D:** 4,00 - 5,49 (Trung bình yếu) [tt_02_d033_p02]

- **Loại không đạt:**
  - **F:** dưới 4,00 (Kém) [tt_02_d033_p02]

**Citations:** `['tt_02_d033_p02']` | **Abstained:** `False`

**Chấm tay:** [ ] Đúng  [ ] Đúng một phần  [x] Sai

**Lý do:** Trích dẫn nhầm quy chế cao đẳng/trung cấp sư phạm (tt_02_d033_p02) thay vì quy chế đại học (tt_01_d012_p02), dẫn đến sai quy tắc làm tròn (2 chữ số thập phân) và biên điểm thang 10.

---

## [dev_019] (numeric_rule)
**Câu hỏi:** Sinh viên đủ điều kiện tốt nghiệp được cấp bằng trong thời hạn bao lâu?

**Đáp án chuẩn:** Trong thời hạn 03 tháng tính từ thời điểm sinh viên đáp ứng đầy đủ điều kiện tốt nghiệp và hoàn thành nghĩa vụ với cơ sở đào tạo.

**Gold chunks:** `['tt_01_d017_p01']`

**Trả lời mô hình:** Sinh viên đủ điều kiện tốt nghiệp được cấp bằng tốt nghiệp trong thời hạn 03 tháng tính từ thời điểm sinh viên đáp ứng đầy đủ điều kiện tốt nghiệp và hoàn thành nghĩa vụ với cơ sở đào tạo [tt_01_d017_p01] (hoặc với Nhà trường [so_tay_sv_d012_p01]).

**Citations:** `['tt_01_d017_p01', 'so_tay_sv_d012_p01']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng thời hạn 03 tháng kể từ khi đủ điều kiện và hoàn thành nghĩa vụ.

---

## [dev_020] (numeric_rule)
**Câu hỏi:** Trong đào tạo trình độ trung cấp, cao đẳng nhóm ngành giáo viên, điều kiện tối thiểu về chuyên cần và điểm kiểm tra để được dự thi kết thúc học phần là gì?

**Đáp án chuẩn:** Người học phải tham dự ít nhất 80% thời gian học tập trên lớp, hoàn thành đủ bài thực hành/thực tập/kiểm tra và có điểm trung bình chung các bài kiểm tra thường xuyên, định kỳ không thấp hơn 4,0 điểm theo thang điểm 10.

**Gold chunks:** `['tt_02_d020_p01']`

**Trả lời mô hình:** Tài liệu hiện có không cung cấp đủ thông tin để trả lời câu hỏi này.

**Citations:** `[]` | **Abstained:** `True`

**Chấm tay:** [ ] Đúng  [ ] Đúng một phần  [x] Sai

**Lý do:** Mô hình từ chối trả lời dù có đáp án trong tt_02_d020_p01 (tối thiểu 80% chuyên cần và điểm kiểm tra ≥ 4,0).

---

## [dev_021] (numeric_rule)
**Câu hỏi:** Hội đồng trường của trường đại học công lập phải có tối thiểu bao nhiêu thành viên và nhiệm kỳ kéo dài bao lâu?

**Đáp án chuẩn:** Số lượng thành viên phải là số lẻ, tối thiểu 15 người (trong đó giảng viên tối thiểu 25%, thành viên ngoài trường tối thiểu 30%); nhiệm kỳ của hội đồng trường là 05 năm.

**Gold chunks:** `['tt_03_d001_p12', 'tt_03_d001_p10']`

**Trả lời mô hình:** Hội đồng trường của trường đại học công lập được quy định:
- Số lượng thành viên tối thiểu là 15 người [tt_03_d001_p10].
- Nhiệm kỳ của hội đồng trường là 05 năm [tt_03_d001_p12].

**Citations:** `['tt_03_d001_p10', 'tt_03_d001_p12']` | **Abstained:** `False`

**Chấm tay:** [X] Đúng  [] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng tối thiểu 15 người và nhiệm kỳ 05 năm, nhưng thiếu điều kiện "số lượng thành viên phải là số lẻ" (và cơ cấu tỷ lệ 25%/30% trong đáp án chuẩn).

---

## [dev_022] (numeric_rule)
**Câu hỏi:** Quyết định kỷ luật khiển trách và cảnh cáo sinh viên sẽ đương nhiên chấm dứt hiệu lực sau bao nhiêu tháng nếu không tái phạm?

**Đáp án chuẩn:** Khiển trách: sau 03 tháng kể từ ngày có quyết định kỷ luật. Cảnh cáo: sau 06 tháng kể từ ngày có quyết định kỷ luật.

**Gold chunks:** `['tt_04_d014_p01']`

**Trả lời mô hình:** Dựa trên tài liệu cung cấp:

- Đối với sinh viên bị kỷ luật khiển trách: Sau 03 tháng kể từ ngày có quyết định kỷ luật, nếu sinh viên không tái phạm hoặc không có những vi phạm đến mức phải xử lý kỷ luật thì đương nhiên được chấm dứt hiệu lực của quyết định kỷ luật [tt_04_d014_p01] [so_tay_sv_d025_p01].
- Đối với sinh viên bị kỷ luật cảnh cáo: Sau 06 tháng kể từ ngày có quyết định kỷ luật, nếu sinh viên không tái phạm hoặc không có những vi phạm đến mức phải xử lý kỷ luật thì đương nhiên được chấm dứt hiệu lực của quyết định kỷ luật [tt_04_d014_p01] [so_tay_sv_d025_p01].

**Citations:** `['tt_04_d014_p01', 'so_tay_sv_d025_p01']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng thời hạn chấm dứt hiệu lực 03 tháng đối với khiển trách và 06 tháng đối với cảnh cáo.

---

## [dev_023] (numeric_rule)
**Câu hỏi:** Khối lượng học tập tối thiểu của chương trình đại học, thạc sĩ và tiến sĩ là bao nhiêu tín chỉ?

**Đáp án chuẩn:** Đại học: tối thiểu 120 tín chỉ (chưa kể GDTC, GDQP-AN). Thạc sĩ: 60 tín chỉ (đầu vào đại học cùng nhóm ngành). Tiến sĩ: 90 tín chỉ (đầu vào thạc sĩ) hoặc 120 tín chỉ (đầu vào đại học cùng nhóm ngành).

**Gold chunks:** `['tt_05_d007_p01']`

**Trả lời mô hình:** Khối lượng học tập tối thiểu của các chương trình đào tạo được quy định cụ thể như sau:

- **Chương trình đào tạo đại học:** 120 tín chỉ, cộng với khối lượng giáo dục thể chất, giáo dục quốc phòng - an ninh theo quy định hiện hành [tt_05_d007_p01].
- **Chương trình đào tạo thạc sĩ:** 60 tín chỉ đối với người có trình độ đại học thuộc cùng nhóm ngành [tt_05_d007_p01]. (Tài liệu chưa nêu rõ khối lượng tối thiểu cho các trường hợp đầu vào khác ở bậc thạc sĩ).
- **Chương trình đào tạo tiến sĩ:** 90 tín chỉ đối với người có trình độ thạc sĩ, và 120 tín chỉ đối với người có trình độ đại học thuộc cùng nhóm ngành [tt_05_d007_p01].

**Citations:** `['tt_05_d007_p01']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đầy đủ và chính xác số tín chỉ tối thiểu cho cả ba bậc đại học, thạc sĩ và tiến sĩ.

---

## [dev_024] (numeric_rule)
**Câu hỏi:** Trường đại học công lập và ngoài công lập phải trích tối thiểu bao nhiêu phần trăm nguồn thu học phí cho quỹ học bổng khuyến khích học tập?

**Đáp án chuẩn:** Tối thiểu 15% nguồn thu học phí hệ giáo dục chính quy đối với trường công lập (và từ nguồn cấp bù đối với trường sư phạm/ngành không thu học phí); tối thiểu 5% đối với trường ngoài công lập.

**Gold chunks:** `['tt_06_d002_p03']`

**Trả lời mô hình:** Theo tài liệu, tỷ lệ trích quỹ học bổng khuyến khích học tập từ nguồn thu học phí hệ giáo dục chính quy được quy định như sau:
* Các trường công lập: Tối thiểu bằng 15% nguồn thu học phí hệ giáo dục chính quy [tt_06_d002_p03].
* Các trường ngoài công lập: Tối thiểu bằng 5% nguồn thu học phí hệ giáo dục chính quy [tt_06_d002_p03].

**Citations:** `['tt_06_d002_p03']` | **Abstained:** `False`

**Chấm tay:** [X] Đúng  [] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng tỷ lệ 15% (công lập) và 5% (ngoài công lập), nhưng thiếu ý về trích từ nguồn học phí Nhà nước cấp bù đối với trường sư phạm/ngành không thu học phí.

---

## [dev_025] (numeric_rule)
**Câu hỏi:** Theo Nghị định 81/2021/NĐ-CP, sinh viên phải nộp hồ sơ xin miễn, giảm học phí trong thời hạn bao nhiêu ngày làm việc kể từ ngày khai giảng?

**Đáp án chuẩn:** Trong vòng 45 ngày làm việc kể từ ngày khai giảng năm học.

**Gold chunks:** `['tt_07_d022_p03']`

**Trả lời mô hình:** Theo tài liệu, trong vòng 45 ngày làm việc kể từ ngày khai giảng năm học, sinh viên (thuộc đối tượng được miễn giảm học phí, hỗ trợ tiền đóng học phí, chi phí học tập) phải nộp đơn và các giấy tờ minh chứng để đề nghị miễn, giảm học phí [tt_07_d022_p03].

**Citations:** `['tt_07_d022_p03']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng thời hạn 45 ngày làm việc kể từ ngày khai giảng năm học.

---

## [dev_026] (numeric_rule)
**Câu hỏi:** Thang điểm tối đa của từng nội dung đánh giá kết quả rèn luyện (ý thức học tập, nội quy, hoạt động xã hội, công dân, công tác lớp/thành tích) là bao nhiêu?

**Đáp án chuẩn:** Tổng 100 điểm gồm: ý thức tham gia học tập 0–20 điểm; chấp hành nội quy, quy chế 0–25 điểm; tham gia hoạt động chính trị - xã hội - văn hóa - thể thao 0–20 điểm; ý thức công dân 0–25 điểm; công tác cán bộ lớp/đoàn thể hoặc thành tích đặc biệt 0–10 điểm.

**Gold chunks:** `['tt_08_d007_p01', 'tt_08_d010_p01', 'tt_08_d011_p01', 'tt_08_d009_p01', 'tt_08_d008_p01']`

**Trả lời mô hình:** Tài liệu hiện có không cung cấp đủ thông tin để trả lời câu hỏi này.

**Citations:** `[]` | **Abstained:** `True`

**Chấm tay:** [ ] Đúng  [ ] Đúng một phần  [x] Sai

**Lý do:** Mô hình từ chối trả lời dù có đáp án đủ 5 khung điểm trong tt_08_d007_p01 đến tt_08_d011_p01.

---

## [dev_027] (paraphrase)
**Câu hỏi:** Ở CTUT nếu rớt một môn bắt buộc thì mình có phải học lại môn đó không, và điểm lần sau có đè lên điểm cũ không?

**Đáp án chuẩn:** Có, môn bắt buộc bị điểm F phải đăng ký học lại (hoặc môn tương đương/thay thế nếu không còn mở lớp). Điểm lần học cuối là điểm chính thức của học phần.

**Gold chunks:** `['so_tay_sv_d007_p03']`

**Trả lời mô hình:** Tài liệu hiện có không cung cấp đủ thông tin để trả lời câu hỏi này.

**Citations:** `[]` | **Abstained:** `True`

**Chấm tay:** [ ] Đúng  [ ] Đúng một phần  [x] Sai

**Lý do:** Mô hình từ chối trả lời dù có đáp án trong so_tay_sv_d007_p03.

---

## [dev_028] (paraphrase)
**Câu hỏi:** Mình lỡ đăng ký môn rồi mà quên đóng tiền đúng hạn thì nhà trường có hủy lớp của mình không?

**Đáp án chuẩn:** Có. Nếu sinh viên đã đăng ký học phần nhưng không đóng học phí sau thời hạn quy định thì sẽ bị xóa tên khỏi danh sách lớp học phần trên hệ thống đăng ký.

**Gold chunks:** `['so_tay_sv_d005_p02']`

**Trả lời mô hình:** Có, sinh viên đã đăng ký học phần mà không đóng học phí sau thời hạn quy định sẽ bị xóa tên trong danh sách lớp học phần trên hệ thống đăng ký học tập [so_tay_sv_d005_p02].

**Citations:** `['so_tay_sv_d005_p02']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng là sẽ bị xóa tên khỏi danh sách lớp học phần trên hệ thống đăng ký học tập.

---

## [dev_029] (paraphrase)
**Câu hỏi:** Học đại học mà nhờ bạn đi thi hộ thì bị phạt nặng cỡ nào, tái phạm lần hai có bị đuổi học luôn không?

**Đáp án chuẩn:** Lần thứ nhất bị đình chỉ học tập 01 năm; tái phạm lần thứ hai bị buộc thôi học (áp dụng cho cả người thi hộ và người nhờ thi hộ).

**Gold chunks:** `['tt_01_d024_p01']`

**Trả lời mô hình:** Theo tài liệu cung cấp, học đại học mà nhờ người thi hộ (hoặc thi hộ) sẽ bị xử lý kỷ luật như sau:
* Vi phạm lần thứ nhất: Bị kỷ luật ở mức **đình chỉ học tập 01 năm** [tt_02_d054_p01] [tt_01_d024_p01] [so_tay_sv_d019_p01].
* Tái phạm lần thứ hai: Bị kỷ luật ở mức **buộc thôi học** [tt_02_d054_p01] [tt_01_d024_p01] [so_tay_sv_d019_p01].

**Citations:** `['tt_02_d054_p01', 'tt_01_d024_p01', 'so_tay_sv_d019_p01']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng mức kỷ luật lần 1 (đình chỉ 01 năm) và lần 2 (buộc thôi học) cho cả thi hộ và nhờ thi hộ.

---

## [dev_030] (paraphrase)
**Câu hỏi:** Nếu mình muốn học thêm một bằng đại học nữa song song với ngành hiện tại thì năm nhất có đăng ký được chưa?

**Đáp án chuẩn:** Chưa. Sớm nhất phải đến khi đã được xếp trình độ năm thứ hai của chương trình thứ nhất mới được đăng ký học chương trình thứ hai, kèm điều kiện điểm trung bình tích lũy đạt từ khá trở lên (và đạt ngưỡng bảo đảm chất lượng) hoặc từ trung bình trở lên (và đạt điều kiện trúng tuyển của ngành thứ hai).

**Gold chunks:** `['tt_01_d022_p01']`

**Trả lời mô hình:** Theo tài liệu, sinh viên được đăng ký học chương trình đào tạo thứ hai sớm nhất khi đã được xếp trình độ năm thứ hai của chương trình đào tạo thứ nhất [tt_01_d022_p02] [so_tay_sv_d017_p01]. Do đó, trong năm nhất bạn chưa thể đăng ký học chương trình thứ hai.

**Citations:** `['tt_01_d022_p02', 'so_tay_sv_d017_p01']` | **Abstained:** `False`

**Chấm tay:** [X] Đúng  [] Đúng một phần  [ ] Sai

**Lý do:** Trả lời đúng chưa đăng ký được ở năm nhất (sớm nhất năm hai), nhưng thiếu các điều kiện học lực/trúng tuyển đi kèm và không trùng mã chunk vàng (trích dẫn tt_01_d022_p02 thay vì tt_01_d022_p01).

---

## [dev_031] (paraphrase)
**Câu hỏi:** Mình học cao đẳng sư phạm mà bị trượt một môn thi tốt nghiệp thì được thi lại tối đa bao nhiêu lần?

**Đáp án chuẩn:** Nếu môn thi tốt nghiệp dưới 5,0 điểm thì được thi lại không quá 03 lần ở các kỳ thi tốt nghiệp khác trong thời gian tối đa cho phép.

**Gold chunks:** `['tt_02_d043_p02']`

**Trả lời mô hình:** Theo quy định, người học có môn thi tốt nghiệp dưới 5,0 điểm thì được dự thi lại môn thi tốt nghiệp đó không quá 03 lần ở các kỳ thi tốt nghiệp khác trong thời gian tối đa cho phép [tt_02_d043_p02]. 

Đối với người học có giấy xác nhận khuyết tật theo quy định của Luật Người khuyết tật, nếu có môn thi tốt nghiệp dưới 5,0 điểm thì được thủ trưởng cơ sở đào tạo giáo viên xem xét ưu tiên số lần dự thi lại môn thi tốt nghiệp đó trong quỹ thời gian tối đa hoàn thành chương trình theo quy định [tt_02_d043_p02].

**Citations:** `['tt_02_d043_p02']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng tối đa 03 lần thi lại môn tốt nghiệp dưới 5,0 điểm (bổ sung thêm ý ưu tiên người khuyết tật có thật trong cùng chunk).

---

## [dev_032] (paraphrase)
**Câu hỏi:** Sinh viên có được phép hút thuốc, uống bia rượu trong khuôn viên trường hoặc chia sẻ bài viết bôi nhọ trên mạng xã hội không?

**Đáp án chuẩn:** Không. Quy chế nghiêm cấm hút thuốc, uống rượu bia trong trường, say rượu bia khi đến lớp, cũng như đăng tải/bình luận/chia sẻ nội dung dung tục, bạo lực, xuyên tạc, vu khống, xúc phạm uy tín tổ chức hoặc danh dự cá nhân trên Internet.

**Gold chunks:** `['tt_04_d009_p01']`

**Trả lời mô hình:** Theo tài liệu, quy định về các vấn đề này như sau:

* **Về việc hút thuốc, uống rượu bia:** Sinh viên không được hút thuốc, uống rượu, bia trong trường học/khuôn viên Trường, và không được say rượu, bia khi đến lớp học [so_tay_sv_d022_p01] [tt_04_d009_p01] [so_tay_sv_d043_p01].
* **Về việc chia sẻ bài viết bôi nhọ trên mạng xã hội:** Sinh viên không được đăng tải, bình luận, chia sẻ bài viết, hình ảnh có nội dung xuyên tạc, vu khống, xúc phạm uy tín của tổ chức, danh dự và nhân phẩm của cá nhân trên mạng Internet [so_tay_sv_d022_p01] [tt_04_d009_p01].

**Citations:** `['so_tay_sv_d022_p01', 'tt_04_d009_p01', 'so_tay_sv_d043_p01']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Trả lời đúng cả hai nội dung hỏi về cấm hút thuốc/rượu bia và cấm đăng tải/chia sẻ nội dung xuyên tạc, vu khống, xúc phạm trên Internet.

---

## [dev_033] (paraphrase)
**Câu hỏi:** Chương trình học ở trường đại học có bắt buộc phải rà soát lại sau một khoảng thời gian không, hay giữ nguyên mãi?

**Đáp án chuẩn:** Có. Chương trình đào tạo phải thường xuyên được rà soát, đánh giá, cập nhật và chu kỳ đánh giá tổng thể tối đa là 05 năm; mỗi chuẩn đầu ra phải được đánh giá ít nhất hai lần trong chu kỳ.

**Gold chunks:** `['tt_05_d019_p01']`

**Trả lời mô hình:** Chương trình học ở trường đại học không được giữ nguyên mãi mà bắt buộc phải rà soát, đánh giá và cập nhật theo các quy định sau:

* Chương trình đào tạo phải thường xuyên được rà soát, đánh giá, cập nhật; kết quả rà soát, đánh giá phải được cơ sở đào tạo áp dụng để cải tiến, nâng cao chất lượng đào tạo [tt_05_d019_p01].
* Chu kỳ đánh giá tổng thể chương trình đào tạo tối đa là 05 năm [tt_05_d019_p01].
* Chuẩn chương trình đào tạo phải được rà soát, chỉnh sửa, cập nhật định kỳ ít nhất một lần trong 05 năm, hoặc theo quyết định của Bộ Giáo dục và Đào tạo trong trường hợp cần thiết [tt_05_d016_p01].

**Citations:** `['tt_05_d019_p01', 'tt_05_d016_p01']` | **Abstained:** `False`

**Chấm tay:** [X] Đúng  [] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng nghĩa vụ rà soát thường xuyên và chu kỳ tối đa 05 năm, nhưng thiếu ý "mỗi chuẩn đầu ra phải được đánh giá ít nhất hai lần trong chu kỳ".

---

## [dev_034] (paraphrase)
**Câu hỏi:** Học bổng khuyến khích ở trường đại học một năm học sinh viên được nhận mấy tháng tiền?

**Đáp án chuẩn:** Học bổng khuyến khích học tập được cấp theo từng học kỳ và cấp 10 tháng trong một năm học.

**Gold chunks:** `['tt_06_d002_p02']`

**Trả lời mô hình:** Theo tài liệu, đối với cơ sở giáo dục đại học, học bổng khuyến khích học tập được cấp theo từng học kỳ và cấp 10 tháng trong năm học [tt_06_d002_p02].

**Citations:** `['tt_06_d002_p02']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng học bổng khuyến khích được cấp theo từng học kỳ và 10 tháng trong năm học.

---

## [dev_035] (paraphrase)
**Câu hỏi:** Nếu mình thuộc diện chính sách nhưng bị ở lại lớp hoặc phải học lại một môn thì có được miễn giảm tiền học cho lần học lại đó không?

**Đáp án chuẩn:** Không áp dụng chế độ miễn, giảm học phí trong thời gian học lưu ban, học lại, học bổ sung hoặc bị kỷ luật ngừng học/buộc thôi học. Chỉ được xem xét tiếp tục hưởng nếu dừng học/học lại/lưu ban (không quá một lần) do ốm đau, tai nạn hoặc lý do bất khả kháng.

**Gold chunks:** `['tt_07_d023_p03']`

**Trả lời mô hình:** Không áp dụng chế độ miễn giảm học phí, hỗ trợ chi phí học tập trong thời gian người học bị kỷ luật ngừng học hoặc buộc thôi học, học lưu ban, học lại, học bổ sung [tt_07_d023_p03]. 

Trường hợp người học phải dừng học, học lại, lưu ban (không quá một lần) do ốm đau, tai nạn hoặc dừng học vì lý do bất khả kháng không do kỷ luật hoặc tự thôi học thì thủ trưởng cơ sở giáo dục xem xét cho tiếp tục học tập theo quy định và tiếp tục được hưởng chính sách hỗ trợ [tt_07_d023_p03].

**Citations:** `['tt_07_d023_p03']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đầy đủ quy định không áp dụng cho học lại/lưu ban/bổ sung/kỷ luật và cả ngoại lệ bất khả kháng tối đa 01 lần.

---

## [dev_036] (paraphrase)
**Câu hỏi:** Nếu kỳ nào mình cũng bị điểm rèn luyện thấp dưới trung bình hai học kỳ liên tiếp thì có bị cho nghỉ học không?

**Đáp án chuẩn:** Có. Nếu xếp loại rèn luyện yếu, kém hai học kỳ liên tiếp thì phải tạm ngừng học ít nhất 01 học kỳ ở học kỳ tiếp theo; nếu bị yếu, kém hai học kỳ liên tiếp lần thứ hai thì bị buộc thôi học.

**Gold chunks:** `['tt_08_d017_p01']`

**Trả lời mô hình:** Có, nếu bạn bị xếp loại rèn luyện yếu, kém trong hai học kỳ liên tiếp thì bạn phải tạm ngừng học ít nhất một học kỳ ở học kỳ tiếp theo [so_tay_sv_d042_p01] [tt_08_d017_p01]. Ngoài ra, sinh viên cũng bị đình chỉ học tập 01 học kỳ nếu có điểm rèn luyện xếp loại yếu, kém trong 02 học kỳ liên tiếp [so_tay_sv_d014_p01]. 

Nếu tình trạng bị xếp loại rèn luyện yếu, kém trong hai học kỳ liên tiếp lặp lại lần thứ hai, bạn sẽ bị buộc thôi học [so_tay_sv_d042_p01] [tt_08_d017_p01]. Đồng thời, trường hợp có điểm rèn luyện xếp loại yếu, kém 2 học kỳ liên tiếp và vi phạm lần thứ hai trong toàn khóa học cũng là trường hợp bị buộc thôi học [so_tay_sv_d014_p01].

**Citations:** `['so_tay_sv_d042_p01', 'tt_08_d017_p01', 'so_tay_sv_d014_p01']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng bị tạm ngừng học ít nhất 01 học kỳ nếu yếu, kém 2 kỳ liên tiếp và bị buộc thôi học nếu lặp lại lần thứ hai.

---

## [dev_037] (multi_hop)
**Câu hỏi:** Một sinh viên CTUT có điểm trung bình tích lũy 3,65 (loại Xuất sắc) và điểm rèn luyện 88 điểm (không bị kỷ luật, đăng ký 16 tín chỉ, không có điểm thi dưới 5) thì được xét học bổng loại nào và mức tiền dự kiến gấp mấy lần loại Khá?

**Đáp án chuẩn:** Điểm rèn luyện 88 thuộc loại Tốt (80 đến dưới 90). Theo bảng xếp loại học bổng, học tập Xuất sắc + rèn luyện Tốt sẽ được xếp học bổng loại Giỏi, với mức dự kiến bằng 1,1 lần mức học bổng loại Khá.

**Gold chunks:** `['so_tay_sv_d027_p01', 'so_tay_sv_d037_p01', 'so_tay_sv_d029_p01', 'so_tay_sv_d028_p01']`

**Trả lời mô hình:** Căn cứ vào tài liệu, sinh viên có điểm kết quả học tập loại Xuất sắc và điểm rèn luyện xuất sắc được xếp loại học bổng Khuyến khích học tập là loại **Xuất sắc** [so_tay_sv_d028_p01]. 

Mức học bổng loại Xuất sắc (dự kiến) **bằng 1,2 lần** mức học bổng loại Khá [so_tay_sv_d029_p01].

**Citations:** `['so_tay_sv_d028_p01', 'so_tay_sv_d029_p01']` | **Abstained:** `False`

**Chấm tay:** [ ] Đúng  [ ] Đúng một phần  [x] Sai

**Lý do:** Sai bước suy luận đầu tiên: 88 điểm rèn luyện là loại Tốt (không phải Xuất sắc), nên đúng phải là học bổng loại Giỏi (1,1 lần loại Khá), không phải loại Xuất sắc (1,2 lần).

---

## [dev_038] (multi_hop)
**Câu hỏi:** So sánh điều kiện bị hạ hạng tốt nghiệp (từ Xuất sắc/Giỏi xuống một mức) do học lại giữa quy định đại học và quy định cao đẳng/trung cấp sư phạm?

**Đáp án chuẩn:** Với trình độ đại học, bị giảm một mức khi khối lượng học phần phải học lại vượt quá 5% tổng số tín chỉ toàn chương trình. Với cao đẳng/trung cấp sư phạm, chỉ cần có từ một môn học/học phần trở lên phải thi lại, học lại (hoặc bảo vệ lại chuyên đề/khóa luận, hoặc có ít nhất một học phần bị điểm D sau khi quy đổi) là đã bị giảm một mức.

**Gold chunks:** `['tt_01_d018_p01', 'tt_02_d037_p01']`

**Trả lời mô hình:** Tài liệu hiện có không cung cấp đủ thông tin để trả lời câu hỏi này.

**Citations:** `[]` | **Abstained:** `True`

**Chấm tay:** [ ] Đúng  [ ] Đúng một phần  [x] Sai

**Lý do:** Mô hình từ chối trả lời dù có đáp án so sánh trong tt_01_d018_p01 và tt_02_d037_p01.

---

## [dev_039] (multi_hop)
**Câu hỏi:** Nếu một sinh viên đại học chính quy bị kỷ luật mức cảnh cáo thì sau bao lâu quyết định kỷ luật hết hiệu lực, và trong thời gian đang bị cảnh cáo đó điểm rèn luyện tối đa được xếp loại gì?

**Đáp án chuẩn:** Theo Quy chế công tác sinh viên, kỷ luật cảnh cáo chấm dứt hiệu lực sau 06 tháng kể từ ngày có quyết định nếu không tái phạm. Theo Quy chế đánh giá kết quả rèn luyện, trong thời gian bị kỷ luật mức cảnh cáo, kết quả rèn luyện không được vượt quá loại trung bình.

**Gold chunks:** `['tt_04_d014_p01', 'tt_08_d013_p01']`

**Trả lời mô hình:** Dựa trên tài liệu được cung cấp:

- **Thời gian hết hiệu lực của quyết định kỷ luật:** Đối với sinh viên bị kỷ luật cảnh cáo, sau **06 tháng** kể từ ngày có quyết định kỷ luật, nếu sinh viên không tái phạm hoặc không có những vi phạm đến mức phải xử lý kỷ luật thì đương nhiên được chấm dứt hiệu lực của quyết định kỷ luật và được hưởng quyền lợi của sinh viên kể từ ngày quyết định kỷ luật chấm dứt hiệu lực [tt_04_d014_p01] [so_tay_sv_d025_p01].
- **Mức đánh giá kết quả rèn luyện trong thời gian bị cảnh cáo:** Trong thời gian người học bị kỷ luật mức cảnh cáo, khi đánh giá kết quả rèn luyện **không được vượt quá loại trung bình** [tt_08_d013_p01] [so_tay_sv_d038_p01].

**Citations:** `['tt_04_d014_p01', 'so_tay_sv_d025_p01', 'tt_08_d013_p01', 'so_tay_sv_d038_p01']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đúng cả 2 vế: hết hiệu lực sau 06 tháng (nếu không tái phạm) và điểm rèn luyện tối đa xếp loại trung bình.

---

## [dev_040] (multi_hop)
**Câu hỏi:** Sự khác nhau về cách tính ngưỡng cảnh báo học tập dựa trên số tín chỉ nợ/không đạt giữa quy chế đại học và quy chế cao đẳng/trung cấp sư phạm là gì?

**Đáp án chuẩn:** Ở trình độ đại học, cảnh báo khi tổng số tín chỉ không đạt trong học kỳ vượt quá 50% khối lượng đã đăng ký trong học kỳ, hoặc tổng số tín chỉ nợ đọng từ đầu khóa vượt quá 24 tín chỉ. Ở cao đẳng/trung cấp sư phạm, cảnh báo khi tổng số tín chỉ các học phần bị điểm F còn tồn đọng tính từ đầu khóa vượt quá 20% số tín chỉ đã học từ đầu khóa.

**Gold chunks:** `['tt_01_d014_p01', 'tt_02_d035_p01']`

**Trả lời mô hình:** Tài liệu hiện có không cung cấp đủ thông tin để trả lời câu hỏi này.

**Citations:** `[]` | **Abstained:** `True`

**Chấm tay:** [ ] Đúng  [ ] Đúng một phần  [x] Sai

**Lý do:** Mô hình từ chối trả lời dù có đáp án so sánh trong tt_01_d014_p01 và tt_02_d035_p01.

---

## [dev_041] (multi_hop)
**Câu hỏi:** Chương trình đào tạo thạc sĩ cần tối thiểu bao nhiêu tín chỉ, và nếu theo định hướng nghiên cứu thì khối lượng nghiên cứu khoa học (gồm luận văn và đồ án/dự án/chuyên đề) chiếm bao nhiêu tín chỉ?

**Đáp án chuẩn:** Chương trình đào tạo thạc sĩ yêu cầu tối thiểu 60 tín chỉ đối với người có trình độ đại học cùng nhóm ngành. Theo định hướng nghiên cứu, khối lượng nghiên cứu khoa học từ 24 đến 30 tín chỉ, bao gồm 12 đến 15 tín chỉ cho luận văn và 12 đến 15 tín chỉ cho các đồ án, dự án, chuyên đề nghiên cứu khác.

**Gold chunks:** `['tt_05_d007_p01', 'tt_05_d008_p02']`

**Trả lời mô hình:** Dựa trên tài liệu được cung cấp:

* Khối lượng học tập tối thiểu của chương trình đào tạo thạc sĩ là **60 tín chỉ** đối với người có trình độ đại học thuộc cùng nhóm ngành [tt_05_d007_p01].
* Đối với chương trình đào tạo thạc sĩ theo định hướng nghiên cứu, khối lượng nghiên cứu khoa học từ **24 đến 30 tín chỉ**, bao gồm:
  * **12 đến 15 tín chỉ** cho luận văn [tt_05_d008_p02].
  * **12 đến 15 tín chỉ** cho các đồ án, dự án, chuyên đề nghiên cứu khác [tt_05_d008_p02].

**Citations:** `['tt_05_d007_p01', 'tt_05_d008_p02']` | **Abstained:** `False`

**Chấm tay:** [x] Đúng  [ ] Đúng một phần  [ ] Sai

**Lý do:** Nêu đầy đủ và chính xác 60 tín chỉ, 24–30 tín chỉ NCKH (12–15 luận văn và 12–15 đồ án/dự án/chuyên đề khác).

---

## [dev_042] (multi_hop)
**Câu hỏi:** Trường đại học công lập chưa tự chủ và đã tự bảo đảm chi thường xuyên, chi đầu tư khác nhau thế nào về mức trần học phí khối ngành Công nghệ thông tin năm học 2021-2022, và một năm học được thu tối đa mấy tháng?

**Đáp án chuẩn:** Khối ngành V (gồm Công nghệ thông tin) năm học 2021-2022: trường chưa tự bảo đảm chi thường xuyên và chi đầu tư có trần 1.170 nghìn đồng/SV/tháng; trường tự bảo đảm chi thường xuyên và chi đầu tư có trần 2.400 nghìn đồng/SV/tháng. Học phí đại học được thu tối đa 10 tháng/năm.

**Gold chunks:** `['tt_07_d012_p02', 'tt_07_d013_p01']`

**Trả lời mô hình:** Dựa trên tài liệu được cung cấp, sự khác nhau về mức trần học phí khối ngành Công nghệ thông tin (thuộc Khối ngành V: Toán, thống kê máy tính, công nghệ thông tin, công nghệ kỹ thuật, kỹ thuật, sản xuất và chế biến, kiến trúc và xây dựng, nông lâm nghiệp và thủy sản, thú y) năm học 2021-2022 như sau:

* **Cơ sở giáo dục đại học công lập chưa tự bảo đảm chi thường xuyên và chi đầu tư** (chưa tự chủ): Mức trần học phí là **1.170** nghìn đồng/sinh viên/tháng [tt_07_d012_p02].
* **Cơ sở giáo dục đại học công lập tự bảo đảm chi thường xuyên và chi đầu tư**: Mức trần học phí là **2.400** nghìn đồng/sinh viên/tháng [tt_07_d012_p02].

Tài liệu hiện có không cung cấp đủ thông tin để trả lời câu hỏi này về số tháng tối đa được thu trong một năm học.

**Citations:** `['tt_07_d012_p02']` | **Abstained:** `False`

**Chấm tay:** [ ] Đúng  [x] Đúng một phần  [ ] Sai

**Lý do:** Trả lời đúng mức trần học phí hai nhóm trường (1.170 và 2.400 nghìn đồng/SV/tháng) nhưng từ chối trả lời vế thứ hai về số tháng thu tối đa (10 tháng/năm).

---

