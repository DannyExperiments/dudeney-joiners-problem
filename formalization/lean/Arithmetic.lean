import Std

set_option autoImplicit false

namespace Joiners

private theorem squareCoefficientsModFive (a b : Fin 5) :
    (4 * (a.val * a.val) + 2 * (b.val * b.val)) % 5 = 0 →
    a.val = 0 ∧ b.val = 0 := by
  have h : ∀ x y : Fin 5,
      (4 * (x.val * x.val) + 2 * (y.val * y.val)) % 5 = 0 →
      x.val = 0 ∧ y.val = 0 := by decide
  exact h a b

private theorem coefficientReduction (c n : Nat) :
    (c * ((n % 5) * (n % 5))) % 5 = (c * (n * n)) % 5 := by
  rw [Nat.mul_mod c ((n % 5) * (n % 5)), Nat.mul_mod c (n * n), Nat.mul_mod n n]

private theorem coefficientsDivisibleByFive (a b : Nat)
    (h : (4 * (a * a) + 2 * (b * b)) % 5 = 0) : a % 5 = 0 ∧ b % 5 = 0 := by
  have hres :
      (4 * ((a % 5) * (a % 5)) + 2 * ((b % 5) * (b % 5))) % 5 = 0 := by
    rw [Nat.add_mod, coefficientReduction, coefficientReduction, ← Nat.add_mod]
    exact h
  exact squareCoefficientsModFive ⟨a % 5, Nat.mod_lt a (by decide)⟩
      ⟨b % 5, Nat.mod_lt b (by decide)⟩ hres

private theorem squareDivisibleByFive (n : Nat) (h : (n * n) % 5 = 0) : n % 5 = 0 := by
  have hmod : ((n % 5) * (n % 5)) % 5 = 0 := by rwa [Nat.mul_mod n n] at h
  have residues : ∀ r : Fin 5, (r.val * r.val) % 5 = 0 → r.val = 0 := by decide
  exact residues ⟨n % 5, Nat.mod_lt n (by decide)⟩ hmod

private theorem squareCoefficientEquation (k a b : Nat)
    (h : 5 * (k * k) = 4 * (a * a) + 2 * (b * b)) : k = 0 := by
  induction k using Nat.strongRecOn generalizing a b with
  | ind k ih =>
    by_cases hk : k = 0
    · exact hk
    have hab : a % 5 = 0 ∧ b % 5 = 0 := by
      apply coefficientsDivisibleByFive
      rw [← h, Nat.mul_mod]
      simp
    have ha : 5 * (a / 5) = a := by simpa [hab.1] using Nat.div_add_mod a 5
    have hb : 5 * (b / 5) = b := by simpa [hab.2] using Nat.div_add_mod b 5
    let a' := a / 5
    let b' := b / 5
    have hfact : 5 * (k * k) = 5 * (5 * (4 * (a' * a') + 2 * (b' * b'))) := by
      calc
        5 * (k * k) = 4 * (a * a) + 2 * (b * b) := h
        _ = 4 * ((5 * a') * (5 * a')) + 2 * ((5 * b') * (5 * b')) := by rw [ha, hb]
        _ = 5 * (5 * (4 * (a' * a') + 2 * (b' * b'))) := by grind
    have hdiv := Nat.mul_left_cancel (by decide : 0 < 5) hfact
    have hkmod : k % 5 = 0 := by
      apply squareDivisibleByFive
      rw [hdiv, Nat.mul_mod]
      simp
    let k' := k / 5
    have hk' : 5 * k' = k := by simpa [k', hkmod] using Nat.div_add_mod k 5
    have hsmall : k' < k := Nat.div_lt_self (by omega) (by decide)
    have hscaled : 5 * (5 * (k' * k')) = 5 * (4 * (a' * a') + 2 * (b' * b')) := by
      calc
        5 * (5 * (k' * k')) = (5 * k') * (5 * k') := by grind
        _ = 5 * (4 * (a' * a') + 2 * (b' * b')) := by rwa [hk']
    have hzero := ih k' hsmall a' b' (Nat.mul_left_cancel (by decide : 0 < 5) hscaled)
    simp [hzero] at hk'
    exact hk'.symm

/-- The rational coefficient equation after squaring the signed edge sum in
Section 2 forces the signed square count to vanish. -/
theorem signedSquareCountZero (k a b : Int)
    (h : 5 * (k * k) = 4 * (a * a) + 2 * (b * b)) : k = 0 := by
  have ha : 0 ≤ 4 * (a * a) := Int.mul_nonneg (by decide) (by simpa only [Int.pow_succ, Int.pow_zero, Int.one_mul] using Int.sq_nonneg _)
  have hb : 0 ≤ 2 * (b * b) := Int.mul_nonneg (by decide) (by simpa only [Int.pow_succ, Int.pow_zero, Int.one_mul] using Int.sq_nonneg _)
  have hNat := congrArg Int.natAbs h
  rw [Int.natAbs_add_of_nonneg ha hb] at hNat
  simp only [Int.natAbs_mul] at hNat
  have hk := squareCoefficientEquation k.natAbs a.natAbs b.natAbs hNat
  exact Int.natAbs_eq_zero.mp hk

#print axioms Joiners.signedSquareCountZero

end Joiners
