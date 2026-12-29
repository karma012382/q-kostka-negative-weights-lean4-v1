/- KΛRMA Research. Grade C. Arithmetic and recurrence model only. -/
namespace StripModel


def padd : List Int → List Int → List Int
  | [], q => q
  | p, [] => p
  | a :: p, b :: q => (a + b) :: padd p q


def psmul (c : Int) : List Int → List Int
  | [] => []
  | a :: p => (c * a) :: psmul c p


def pshift : Nat → List Int → List Int
  | 0, p => p
  | k + 1, p => 0 :: pshift k p


def strips : Nat → Nat → List Nat → Nat → List (Int × List Nat)
  | prev, cap, [], r =>
      if r = 0 then [(1, [])]
      else if r ≤ cap then [(if r = prev then 1 else 2, [r])] else []
  | prev, cap, v :: vs, r =>
      ((List.range (r + 1)).filter (fun j => v + j ≤ cap)).flatMap fun j =>
        (strips v (if j = 0 then v - 1 else v) vs (r - j)).map fun p =>
          ((if j = 0 ∨ v + j = prev then p.1 else 2 * p.1), (v + j) :: p.2)


def picks : Int → List Nat → List Nat → List (Int × Nat × List Nat)
  | _, _, [] => []
  | s, pre, x :: xs => (s, x, pre.reverse ++ xs) :: picks (-s) (x :: pre) xs


def L : List Nat → List Nat → List Int
  | [], lam => if lam = [] then [1] else []
  | m :: mu, lam =>
      (picks 1 [] lam).foldr (fun q acc =>
        if m ≤ q.2.1 then
          let r := q.2.1 - m
          let cap := q.2.2.headD 0 + r
          padd (pshift r (psmul q.1
            ((strips (cap + 1) cap q.2.2 r).foldr
              (fun p s => padd (psmul p.1 (L mu p.2)) s) []))) acc
        else acc) []


theorem L_n35 : L [8,7,6,5,4,3,2] [9,8,7,6,5] =
    [0,0,0,0,0,0,-4,28,120,448,1384,2360,2656,2080,1200,544,224,64] := by
  decide +kernel


theorem prop37_boundary_n9 :
    L [4,3,2] [5,4] = [0,0,2,4] ∧ L [5,3,2] [6,4] = [0,0,4,4] := by
  decide +kernel


def hasNeg (p : List Int) : Bool := p.any (fun c => decide (c < 0))


theorem L_insert_n35 (m : Nat) (hm : 10 ≤ m) :
    L [m,8,7,6,5,4,3,2] [m,9,8,7,6,5] =
      [0,0,0,0,0,0,-4,28,120,448,1384,2360,2656,2080,1200,544,224,64] := by
  have k : ∀ x, x ≤ 9 → ¬ m ≤ x := fun x hx h =>
    absurd (Nat.le_trans hm (Nat.le_trans h hx)) (by decide)
  have h0 : L [m,8,7,6,5,4,3,2] [m,9,8,7,6,5] =
      padd (pshift (m - m) (psmul 1
        ((strips (9 + (m - m) + 1) (9 + (m - m)) [9,8,7,6,5] (m - m)).foldr
          (fun p s => padd (psmul p.1 (L [8,7,6,5,4,3,2] p.2)) s) []))) [] := by
    show (if m ≤ m then _ else _) = _
    rw [ite_eq_left (Nat.le_refl m)]
    show padd _ (if m ≤ 9 then _ else (if m ≤ 8 then _ else (if m ≤ 7 then _ else
      (if m ≤ 6 then _ else (if m ≤ 5 then _ else []))))) = _
    rw [ite_eq_right (k 9 (by decide)), ite_eq_right (k 8 (by decide)), ite_eq_right (k 7 (by decide)),
      ite_eq_right (k 6 (by decide)), ite_eq_right (k 5 (by decide))]
    rfl
  rw [h0, Nat.sub_self]
  decide +kernel


theorem neg_n36 : hasNeg (L [8,7,6,5,4,3,2,1] [9,8,7,6,5,1]) = true := by decide +kernel


def isStrict : List Nat → Bool
  | [] => true
  | [a] => decide (0 < a)
  | a :: b :: l => decide (b < a) && isStrict (b :: l)

def wt (l : List Nat) : Nat := l.foldr (· + ·) 0


def NegAt (n : Nat) : Prop :=
  ∃ lam mu, isStrict lam = true ∧ isStrict mu = true ∧ wt lam = n ∧ wt mu = n ∧
    hasNeg (L mu lam) = true


theorem negAt_35_36_ge45 (n : Nat) (h : n = 35 ∨ n = 36 ∨ 45 ≤ n) : NegAt n := by
  rcases h with h | h | h
  · subst h
    exact ⟨[9,8,7,6,5], [8,7,6,5,4,3,2], rfl, rfl, rfl, rfl, by rw [L_n35]; rfl⟩
  · subst h
    exact ⟨[9,8,7,6,5,1], [8,7,6,5,4,3,2,1], rfl, rfl, rfl, rfl, neg_n36⟩
  · obtain ⟨r, hr⟩ := Nat.le.dest h
    have hn : n = (10 + r) + 35 := by
      rw [← hr, Nat.add_right_comm 10 r 35]
    have h10 : 10 ≤ 10 + r := Nat.le_add_right 10 r
    have s9 : decide (9 < 10 + r) = true := decide_eq_true h10
    have s8 : decide (8 < 10 + r) = true := decide_eq_true (Nat.le_trans (by decide) h10)
    refine ⟨[10 + r,9,8,7,6,5], [10 + r,8,7,6,5,4,3,2], ?_, ?_, hn.symm, hn.symm, ?_⟩
    · show (decide (9 < 10 + r) && _) = true
      rw [s9]; rfl
    · show (decide (8 < 10 + r) && _) = true
      rw [s8]; rfl
    · rw [L_insert_n35 (10 + r) h10]; rfl

end StripModel
