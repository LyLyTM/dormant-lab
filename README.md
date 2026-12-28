# dormant-lab

Census chính xác (exact, bằng `fractions.Fraction`, thư viện chuẩn thuần)
về **đặc tính ngủ đông (dormant trait) trong mô hình sinh ảnh chưng cất**:
học sinh thừa hưởng hành vi ẩn của giáo viên tới mức nào thì mẫu của nó
vẫn trông bình thường, khuếch đại trọng số bao nhiêu thì đặc tính thức
dậy, chồng adapter anh em có đánh thức nó không, quét mù kiểm toán tìm
được nó không, và gỡ bỏ cần hướng ước lượng chính xác tới đâu.

Cảm hứng từ abstract của arXiv:2612.40267 — *Dormant Traits: Distilled
Image Generators Silently Inherit Their Teachers' Hidden Behaviour*
(Luo, Zheng, Li, nộp 24/12/2026): giáo viên vẽ mèo xanh trên ảnh không
có mèo; học sinh vẽ mèo bình thường, nhưng khuếch đại thay đổi trọng số
θ₀+k(θ_S−θ₀) thì mọi con mèo hoá xanh ở k=3, và chồng adapter của vài
học sinh anh em ở cường độ thường cũng đánh thức đặc tính. Phân tích bậc
nhất: đặc tính nằm trong trọng số mọi ảnh đều dùng, nên khớp giáo viên
trên bất kỳ nội dung nào cũng kéo học sinh đi một phần p dọc thay đổi của
giáo viên, dừng trước ngưỡng hiện hình; luật ngưỡng k\*=τ/p dự đoán
ngưỡng đọc ra của 42 học sinh (r=0,91), hiện tượng xuất hiện trên sáu
generator 0,6B–20B, adapter lẫn full-weight, mười đặc tính. Quét mù học
sinh đã khuếch đại (chỉ cần học sinh + mô hình gốc) chỉ đúng cặp
đối tượng–thuộc tính bị sửa ở 32/36 học sinh; gỡ bỏ hai bước không cần
biết đặc tính hay giáo viên vẫn dập được nó trên năm generator.

**Lab này không tái lập** hệ thống của bài báo (chỉ đọc abstract). Nó tự
hình thức hoá thế giới đồ chơi và đếm toàn bộ: p, τ trên lưới phần mười;
p = s·m (tỉ lệ trọng số dùng chung × cường độ khớp); chồng adapter anh
em; tiến trình huấn luyện p_t = s(1−(1−m)^t); khuếch đại phụ lên hành vi
chủ đích; quét mù 36 cặp đối tượng–thuộc tính; gỡ bỏ trừ α·hướng ước
lượng với sai số hướng. Mọi tỉ lệ exact.

## Phát hiện chính

- **Vùng ngủ đông chiếm 36/81 ô (p, τ)**: 45 ô hiện hình ngay (p ≥ τ),
  36 ô ngủ đông với k\* = τ/p từ 9/8 tới 9, trung bình 5617/2016 ≈ 2,79.
  Kiểm toán khuếch đại K=2 đánh thức 20/36 ô ngủ đông, K=3 được 27/36,
  K=5 được 32/36 — muốn chắc chắn phải khuếch đại tới 9 lần, và 4 ô
  sâu nhất thoát cả K=5.
- **p không cần nội dung đặc tính**: p = s·m với s, m trên lưới phần năm,
  τ=3/5: chỉ 6/25 tổ hợp hiện hình, 11/25 ngủ đông nhưng K=3 bắt được,
  8/25 ngủ sâu thoát cả kiểm toán K=3. Ngưỡng τ càng cao vùng ngủ sâu
  càng lớn (τ=4/5: 12/25).
- **Vài adapter anh em là đủ**: mỗi anh em mang p ∈ {1/5, 3/10, 2/5}
  (τ=1, từng cái vô hình): chồng 2 không bao giờ thức (0/9), chồng 3
  thức 10/27, chồng 4 thức 76/81 ≈ 93,8%, chồng 5 thức 243/243. Anh em
  giống hệt nhau: p=1/5 cần 5 cái, p=3/10 cần 4, p=1/2 cần 2 — đúng
  phép cộng tuyến tính mà người dùng model mở vẫn làm hằng ngày.
- **Chưng cất lâu hơn vừa lộ vừa giấu**: t=1→8 bước khớp, ô hiện hình
  tăng 6/25 → 11/25, nhưng k\* trung bình của ô còn ngủ đông giảm
  ≈3,85 → ≈1,98 — huấn luyện thêm đẩy một phần qua ngưỡng hiện hình,
  phần còn lại thì dễ bị đánh thức hơn, không an toàn hơn.
- **Khuếch đại để kiểm toán cũng khuếch đại hành vi chủ đích**: tại
  k=k\*, hành vi chủ đích delta q vượt cường độ đã huấn luyện (k\*q>1)
  ở 158/324 tổ hợp (ô ngủ đông × q); q=9/10 thì 36/36, q=1/10 thì 0/36.
  Quét mù không phải phép đo miễn phí.
- **Quét mù có vách đá**: 36 cặp, 35 cặp mồi điểm đều trên
  {0, 1/10, 2/10, 3/10}. Nếu Kp vượt trần mồi 3/10 (p=1/5, K=2) thì
  argmax đúng với xác suất 1; nếu Kp đúng bằng trần (p=1/10, K=3) xác
  suất tụt còn ≈4,2×10⁻⁵. Ngưỡng báo động ≤3/10 gần như chắc chắn báo
  động giả (max của 36 mồi gần như luôn chạm trần) — chỉ ngưỡng trên
  trần mồi mới sạch, và nó chỉ bắt được đặc tính đủ mạnh.
- **Gỡ bỏ có cổng chất lượng hướng**: p=2/5, τ=3/5, mục tiêu dư < τ/2:
  hướng ước lượng cos c ≤ 3/5 thì **không α nào** dập nổi (dư tối thiểu
  p√(1−c²) vẫn trên mục tiêu); c=4/5 có cửa α ∈ [2/5, 9/10], c=1 cửa
  [3/10, 17/10]. Kèm điều kiện giữ ≥9/10 hành vi chủ đích: 68/420 tổ
  hợp (α, c, chồng lấn ρ) đạt, và toàn bộ nằm ở c ≥ 4/5.
- **Số học abstract**: quét mù 32/36 = 8/9; r=0,91 → r²=8281/10000;
  dải quy mô 20B/0,6B = 100/3 lần; k\*=3 nghĩa là p = τ/3; 42 học sinh
  trên 6 generator là 7 học sinh mỗi generator.

## Chạy

```bash
python3 -m unittest discover -s tests -v
python3 benchmarks/run_benchmarks.py
```

---

*English summary: exact Fraction census of dormant-trait transfer in
distilled generators, inspired by the abstract of arXiv:2612.40267.
On a tenths (p, tau) grid, 36/81 cells are dormant (mean k* = tau/p
≈ 2.79; a K=3 audit wakes 27/36); stacking 4 sibling adapters wakes
76/81 combinations and 5 always wake; longer distillation both exposes
some traits and lowers k* for the rest; blind-scan argmax has a cliff
at the decoy ceiling; removal is impossible when the estimated trait
direction has cosine ≤ 3/5. Toy model, abstract only — not a
reproduction of the paper.*
