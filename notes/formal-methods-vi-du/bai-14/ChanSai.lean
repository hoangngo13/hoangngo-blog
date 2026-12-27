-- Bài 14: thử chứng minh một điều SAI. Lean từ chối.
def Le (n : Nat) : Prop := ∃ k, n = 2 * k + 1

theorem le_cong_le (a b : Nat) (ha : Le a) (hb : Le b) : Le (a + b) := by
  obtain ⟨m, hm⟩ := ha
  obtain ⟨n, hn⟩ := hb
  exact ⟨m + n, by omega⟩
