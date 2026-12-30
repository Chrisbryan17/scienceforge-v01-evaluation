import Proof
open ScienceForge
def e0 : List (Nat × Nat × Int) := [(6, 0, (10 : Int)), (6, 1, (8 : Int)), (1, 0, (4 : Int))]
theorem replay_0 : (List.range 24).map (fun h => posterior h e0) = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0] := by decide
def e1 : List (Nat × Nat × Int) := [(6, 0, (25 : Int)), (2, 0, (6 : Int)), (2, 1, (6 : Int))]
theorem replay_1 : (List.range 24).map (fun h => posterior h e1) = [0, 0, 0, 0, 0, 0, 0, 0, 4, 64, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e2 : List (Nat × Nat × Int) := [(6, 0, (36 : Int)), (1, 1, (5 : Int)), (1, 0, (6 : Int))]
theorem replay_2 : (List.range 24).map (fun h => posterior h e2) = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e3 : List (Nat × Nat × Int) := [(6, 0, (5 : Int)), (4, 1, (4 : Int)), (1, 0, (3 : Int))]
theorem replay_3 : (List.range 24).map (fun h => posterior h e3) = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 16, 16, 0, 0, 0, 0, 0, 0] := by decide
def e4 : List (Nat × Nat × Int) := [(6, 0, (10 : Int)), (6, 1, (8 : Int)), (1, 0, (4 : Int))]
theorem replay_4 : (List.range 24).map (fun h => posterior h e4) = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0] := by decide
def e5 : List (Nat × Nat × Int) := [(6, 0, (25 : Int)), (2, 0, (6 : Int)), (2, 1, (6 : Int))]
theorem replay_5 : (List.range 24).map (fun h => posterior h e5) = [0, 0, 0, 0, 0, 0, 0, 0, 4, 64, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e6 : List (Nat × Nat × Int) := [(6, 0, (36 : Int)), (1, 1, (5 : Int)), (1, 0, (6 : Int))]
theorem replay_6 : (List.range 24).map (fun h => posterior h e6) = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e7 : List (Nat × Nat × Int) := [(6, 0, (5 : Int)), (4, 1, (4 : Int)), (1, 0, (3 : Int))]
theorem replay_7 : (List.range 24).map (fun h => posterior h e7) = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 16, 16, 0, 0, 0, 0, 0, 0] := by decide
def e8 : List (Nat × Nat × Int) := [(6, 1, (10 : Int)), (6, 1, (9 : Int))]
theorem replay_8 : (List.range 24).map (fun h => posterior h e8) = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 4, 0, 0] := by decide
def e9 : List (Nat × Nat × Int) := [(6, 1, (25 : Int)), (4, 1, (14 : Int))]
theorem replay_9 : (List.range 24).map (fun h => posterior h e9) = [0, 0, 0, 0, 0, 0, 0, 0, 1, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e10 : List (Nat × Nat × Int) := [(6, 1, (36 : Int)), (6, 1, (37 : Int))]
theorem replay_10 : (List.range 24).map (fun h => posterior h e10) = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e11 : List (Nat × Nat × Int) := [(6, 1, (5 : Int)), (6, 1, (4 : Int))]
theorem replay_11 : (List.range 24).map (fun h => posterior h e11) = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 4, 0, 0, 0, 0, 0, 0] := by decide
def e12 : List (Nat × Nat × Int) := [(6, 0, (10 : Int)), (6, 1, (8 : Int)), (6, 0, (9 : Int))]
theorem replay_12 : (List.range 24).map (fun h => posterior h e12) = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 8, 0, 0, 0] := by decide
def e13 : List (Nat × Nat × Int) := [(6, 0, (25 : Int)), (4, 1, (14 : Int)), (6, 0, (24 : Int))]
theorem replay_13 : (List.range 24).map (fun h => posterior h e13) = [0, 0, 0, 0, 0, 0, 0, 0, 8, 32, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e14 : List (Nat × Nat × Int) := [(6, 0, (36 : Int)), (6, 1, (37 : Int)), (6, 0, (38 : Int))]
theorem replay_14 : (List.range 24).map (fun h => posterior h e14) = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e15 : List (Nat × Nat × Int) := [(6, 0, (5 : Int)), (6, 1, (4 : Int)), (6, 0, (5 : Int))]
theorem replay_15 : (List.range 24).map (fun h => posterior h e15) = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 16, 16, 0, 0, 0, 0, 0, 0] := by decide
def e16 : List (Nat × Nat × Int) := [(6, 0, (25 : Int)), (2, 0, (7 : Int)), (2, 0, (9 : Int)), (1, 0, (3 : Int))]
theorem replay_16 : (List.range 24).map (fun h => posterior h e16) = [0, 0, 0, 0, 16, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e17 : List (Nat × Nat × Int) := [(6, 0, (19 : Int)), (1, 1, (3 : Int)), (1, 0, (3 : Int))]
theorem replay_17 : (List.range 24).map (fun h => posterior h e17) = [0, 0, 32, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e18 : List (Nat × Nat × Int) := [(6, 0, (32 : Int)), (2, 0, (10 : Int)), (2, 0, (9 : Int)), (2, 0, (11 : Int))]
theorem replay_18 : (List.range 24).map (fun h => posterior h e18) = [0, 0, 0, 0, 0, 0, 16, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e19 : List (Nat × Nat × Int) := [(6, 0, (41 : Int)), (1, 1, (6 : Int)), (1, 0, (4 : Int))]
theorem replay_19 : (List.range 24).map (fun h => posterior h e19) = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e20 : List (Nat × Nat × Int) := [(6, 0, (25 : Int)), (2, 0, (7 : Int)), (2, 0, (9 : Int)), (1, 0, (3 : Int))]
theorem replay_20 : (List.range 24).map (fun h => posterior h e20) = [0, 0, 0, 0, 16, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e21 : List (Nat × Nat × Int) := [(6, 0, (19 : Int)), (1, 1, (3 : Int)), (1, 0, (3 : Int))]
theorem replay_21 : (List.range 24).map (fun h => posterior h e21) = [0, 0, 32, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e22 : List (Nat × Nat × Int) := [(6, 0, (32 : Int)), (2, 0, (10 : Int)), (2, 0, (9 : Int)), (2, 0, (11 : Int))]
theorem replay_22 : (List.range 24).map (fun h => posterior h e22) = [0, 0, 0, 0, 0, 0, 16, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e23 : List (Nat × Nat × Int) := [(6, 0, (41 : Int)), (1, 1, (6 : Int)), (1, 0, (4 : Int))]
theorem replay_23 : (List.range 24).map (fun h => posterior h e23) = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e24 : List (Nat × Nat × Int) := [(6, 1, (26 : Int)), (4, 1, (17 : Int))]
theorem replay_24 : (List.range 24).map (fun h => posterior h e24) = [0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e25 : List (Nat × Nat × Int) := [(6, 1, (20 : Int)), (6, 1, (19 : Int))]
theorem replay_25 : (List.range 24).map (fun h => posterior h e25) = [0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e26 : List (Nat × Nat × Int) := [(6, 1, (30 : Int)), (4, 1, (20 : Int))]
theorem replay_26 : (List.range 24).map (fun h => posterior h e26) = [0, 0, 0, 0, 0, 0, 16, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e27 : List (Nat × Nat × Int) := [(6, 1, (42 : Int)), (6, 1, (43 : Int))]
theorem replay_27 : (List.range 24).map (fun h => posterior h e27) = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e28 : List (Nat × Nat × Int) := [(6, 0, (25 : Int)), (4, 1, (16 : Int)), (6, 0, (25 : Int))]
theorem replay_28 : (List.range 24).map (fun h => posterior h e28) = [0, 0, 0, 0, 16, 16, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e29 : List (Nat × Nat × Int) := [(6, 0, (19 : Int)), (6, 1, (18 : Int)), (6, 0, (18 : Int))]
theorem replay_29 : (List.range 24).map (fun h => posterior h e29) = [0, 0, 32, 8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e30 : List (Nat × Nat × Int) := [(6, 0, (32 : Int)), (4, 1, (20 : Int)), (6, 0, (29 : Int))]
theorem replay_30 : (List.range 24).map (fun h => posterior h e30) = [0, 0, 0, 0, 0, 0, 8, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
def e31 : List (Nat × Nat × Int) := [(6, 0, (41 : Int)), (6, 1, (43 : Int)), (6, 0, (41 : Int))]
theorem replay_31 : (List.range 24).map (fun h => posterior h e31) = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0] := by decide
#print axioms ScienceForge.update_order_invariant
#print axioms replay_0
