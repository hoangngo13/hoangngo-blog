-- Bài 14: hai số chẵn cộng lại là số chẵn. Không cần thư viện ngoài.
def Chan (n : Nat) : Prop := ∃ k, n = 2 * k        -- "chẵn" nghĩa là bằng 2 nhân với số nào đó

theorem chan_cong_chan (a b : Nat) (ha : Chan a) (hb : Chan b) : Chan (a + b) := by
  obtain ⟨m, hm⟩ := ha          -- a = 2 * m
  obtain ⟨n, hn⟩ := hb          -- b = 2 * n
  exact ⟨m + n, by rw [hm, hn, Nat.mul_add]⟩       -- a + b = 2 * (m + n)

-- Hàm giờ ca làm của bài 1: đúng với mọi giờ, và omega tự tìm ra chứng minh.
theorem gio_ca_dung (b k : Int) (_hb : 0 ≤ b ∧ b ≤ 23) (hk : 0 ≤ k ∧ k ≤ 23) :
    0 ≤ (k - b) % 24 ∧ (k - b) % 24 ≤ 23 ∧ (b + (k - b) % 24) % 24 = k := by
  omega

#print axioms chan_cong_chan
#print axioms gio_ca_dung
