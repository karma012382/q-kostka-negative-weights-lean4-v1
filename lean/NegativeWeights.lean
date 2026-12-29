/- KΛRMA Research. Grade C. Arithmetic and recurrence model only. -/
import StripRecurrence

namespace StripModel

theorem neg_n44 : hasNeg (L [9,8,7,6,5,4,3,2] [11,10,9,8,6]) = true := by decide +kernel


theorem negAt_35_36_ge44 (n : Nat) (h : n = 35 ∨ n = 36 ∨ 44 ≤ n) : NegAt n := by
  rcases h with h | h | h
  · exact negAt_35_36_ge45 n (Or.inl h)
  · exact negAt_35_36_ge45 n (Or.inr (Or.inl h))
  · rcases Nat.eq_or_lt_of_le h with h | h
    · subst h
      exact ⟨[11,10,9,8,6], [9,8,7,6,5,4,3,2], rfl, rfl, rfl, rfl, neg_n44⟩
    · exact negAt_35_36_ge45 n (Or.inr (Or.inr h))

end StripModel
