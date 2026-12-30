import Std
namespace ScienceForge

def likelihood (mode : Nat) (pred observed : Int) : Nat :=
  let d := (observed - pred).natAbs
  if mode = 0 then
    if d = 0 then 4 else if d = 1 then 2 else if d = 2 then 1 else 0
  else if d = 0 then 4 else if d = 1 then 1 else 0

def update (prior : Nat) (mode : Nat) (pred observed : Int) : Nat :=
  prior * likelihood mode pred observed

theorem update_zero_of_prior_zero (mode : Nat) (p y : Int) :
    update 0 mode p y = 0 := by simp [update]

theorem impossible_never_admitted (prior m : Nat) (p y : Int)
    (h : likelihood m p y = 0) : update prior m p y = 0 := by simp [update, h]

theorem positive_update_exact (prior m : Nat) (p y : Int) :
    update prior m p y > 0 ↔ prior > 0 ∧ likelihood m p y > 0 := by
  simp [update, Nat.pos_iff_ne_zero, Nat.mul_eq_zero]

theorem update_order_invariant (prior m n : Nat) (p y q z : Int) :
    update (update prior m p y) n q z =
      update (update prior n q z) m p y := by
  unfold update
  ac_rfl

def response (family gain offset force : Nat) : Nat :=
  offset + if family = 0 then gain * force else
    if family = 1 then gain * force + force*force / 3
    else gain*3*force/(force+2)

def prediction (h f : Nat) : Int :=
  Int.ofNat (response (h/8) (2+(h%8)/2) (h%2) f)

def posterior (h : Nat) (evidence : List (Nat × Nat × Int)) : Nat :=
  evidence.foldl (fun w (f,m,y) => update w m (prediction h f) y) 1

def candidates (evidence : List (Nat × Nat × Int)) : List Nat :=
  (List.range 24).filter (fun h => posterior h evidence > 0)

theorem candidate_identity (es : List (Nat × Nat × Int)) (h : Nat) :
    h ∈ candidates es ↔ h < 24 ∧ posterior h es > 0 := by
  simp [candidates]

example : candidates [(6,1,37)] = [12, 13] := by decide -- replace below based on exact table
end ScienceForge
