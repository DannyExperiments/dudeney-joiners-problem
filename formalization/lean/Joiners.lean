import Lean

set_option autoImplicit false

/-!
# Arithmetic in Lemma 2 of the Joiner's Problem paper

The indicator identities and finite telescoping below are pointwise. The paper
supplies the geometric cutoff and justifies working outside the null sets.
-/

namespace Joiners

universe u

/-- Subtract the two integer indicator identities at a point. -/
theorem indicator_difference (house square fixed moving moved : Int)
    (source : house = fixed + moving) (target : square = fixed + moved) :
    square - house = moved - moving := by
  rw [source, target]
  omega

private theorem sum_forward_differences (values : Nat → Int) (n : Nat) :
    ((List.range n).map (fun j => values (j + 1) - values j)).sum = values n - values 0 := by
  induction n with
  | zero => simp
  | succ n previous =>
    rw [List.range_succ, List.map_append, List.sum_append_int, previous]
    simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, Int.add_zero]
    omega

/-- The `j`th point obtained by applying the backward map `j` times to `x`. -/
def backwardOrbit {Point : Type u} (backward : Point → Point) (x : Point) : Nat → Point
  | 0 => x
  | j + 1 => backward (backwardOrbit backward x j)

/-- If `f` records the forward difference along the backward orbit through step
`N` and `b` vanishes at step `N + 1`, then `b x` is the negative sum of the
values of `f` at steps `0` through `N`. -/
theorem backward_telescoping {Point : Type u} (backward : Point → Point)
    (x : Point) (b f : Point → Int) (N : Nat)
    (differenceAt : ∀ j ≤ N, f (backwardOrbit backward x j) =
      b (backward (backwardOrbit backward x j)) - b (backwardOrbit backward x j))
    (zeroAtEnd : b (backwardOrbit backward x (N + 1)) = 0) :
    b x = -((List.range (N + 1)).map (fun j => f (backwardOrbit backward x j))).sum := by
  let values := fun j => b (backwardOrbit backward x j)
  have matchingValues : (List.range (N + 1)).map (fun j => f (backwardOrbit backward x j)) =
      (List.range (N + 1)).map (fun j => values (j + 1) - values j) := by
    apply List.map_congr_left
    intro j inRange
    exact differenceAt j (Nat.le_of_lt_succ (List.mem_range.mp inRange))
  rw [matchingValues, sum_forward_differences]
  change b x = -(b (backwardOrbit backward x (N + 1)) - b x)
  rw [zeroAtEnd]
  omega

#print axioms Joiners.indicator_difference
#print axioms Joiners.backward_telescoping

end Joiners
