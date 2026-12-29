/- KΛRMA Research. Grade C. Arithmetic and recurrence model only. -/
namespace BoundaryFacts

theorem boundaryMovesOut (m r : Nat) (hr : 1 ≤ r) :
    ¬ (m + r ≤ m) :=
  Nat.not_le_of_gt (Nat.lt_add_of_pos_right hr)

theorem minWidthGivenHead (m l n : Nat) (h : 4 ≤ m) (k : m < l)
    (w : l + m ≤ n) : 9 ≤ n :=
  Nat.le_trans (Nat.add_le_add (Nat.le_trans (Nat.succ_le_succ h) k) h) w

theorem dropRight (a b c : Nat) (h : a + c ≤ b + c) : a ≤ b := by
  induction c with
  | zero => exact h
  | succ c ih => exact ih (Nat.le_of_succ_le_succ h)

theorem separatedStrip (m u v : Nat) (h : m ≤ u) (s : u + v + 3 ≤ m + m) :
    v + 3 ≤ m := by
  apply dropRight _ _ m
  rw [Nat.add_comm (v+3) m, ← Nat.add_assoc]
  exact Nat.le_trans (Nat.add_le_add_right (Nat.add_le_add_right h _) _) s

theorem scaledEquality (T H K : Nat) (hT : 0 < T)
    (h : T * H = T * K) : H = K := Nat.eq_of_mul_eq_mul_left hT h

end BoundaryFacts
