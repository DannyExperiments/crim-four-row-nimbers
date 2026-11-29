import Std

namespace CRIM

/-- Reduce a column-height multiplicity to a digit of the printed table. -/
def digit (n : Nat) : Nat := if n < 4 then n else 4 + n % 2

/-- The larger auxiliary representative used to test the mex identities. -/
def rep (n : Nat) : Nat := if n < 6 then n else 6 + n % 2

theorem rep_le_seven (n : Nat) : rep n ≤ 7 := by
  unfold rep
  split <;> omega

theorem digit_le_five (n : Nat) : digit n ≤ 5 := by
  unfold digit
  split <;> omega

theorem rep_zero (n : Nat) : rep n = 0 ↔ n = 0 := by
  unfold rep
  split <;> omega

theorem rep_one (n : Nat) : rep n = 1 ↔ n = 1 := by
  unfold rep
  split <;> omega

theorem rep_pos (n : Nat) : 0 < rep n ↔ 0 < n := by
  unfold rep
  split <;> omega

private theorem rep_mod (n : Nat) : rep n % 2 = n % 2 := by
  unfold rep
  split <;> omega

private theorem large_rep (n : Nat) (hn : 6 ≤ n) : 6 ≤ rep n := by
  unfold rep
  split <;> omega

private theorem large_digit (n : Nat) (hn : 4 ≤ n) : digit n = 4 + n % 2 := by
  simp [digit, Nat.not_lt.mpr hn]

theorem same_digit (n : Nat) : digit (rep n) = digit n := by
  by_cases small : n < 6
  · simp [rep, small]
  · have h := large_rep n (by omega)
    rw [large_digit _ (by omega), large_digit _ (by omega), rep_mod]

/-- With natural truncated subtraction this identity also holds at zero. -/
theorem column_predecessor (n : Nat) :
    digit (rep n - 1) = digit (n - 1) := by
  by_cases small : n < 6
  · simp [rep, small]
  · have h := large_rep n (by omega)
    have hm := rep_mod n
    rw [large_digit _ (by omega), large_digit _ (by omega)]
    omega

theorem legal_column_step (n : Nat) (legal : 0 < n) :
    0 < rep n ∧ digit (rep n - 1) = digit (n - 1) :=
  ⟨(rep_pos n).mpr legal, column_predecessor n⟩

theorem merged_gaps (m n : Nat) :
    digit (rep m + rep n) = digit (m + n) := by
  by_cases sm : m < 6
  · by_cases sn : n < 6
    · simp [rep, sm, sn]
    · have h := large_rep n (by omega)
      rw [large_digit _ (by omega), large_digit _ (by omega)]
      have hm := rep_mod m
      have hn := rep_mod n
      omega
  · have h := large_rep m (by omega)
    rw [large_digit _ (by omega), large_digit _ (by omega)]
    have hm := rep_mod m
    have hn := rep_mod n
    omega

theorem remove_pair (n : Nat) (six : 6 ≤ n) : digit (n - 2) = digit n := by
  rw [large_digit _ (by omega), large_digit _ (by omega)]
  omega

#print axioms rep_le_seven
#print axioms digit_le_five
#print axioms rep_zero
#print axioms rep_one
#print axioms rep_pos
#print axioms same_digit
#print axioms column_predecessor
#print axioms legal_column_step
#print axioms merged_gaps
#print axioms remove_pair
end CRIM
