---- MODULE Reservation ----
EXTENDS Naturals, FiniteSets
VARIABLE owners
Init == owners = {}
Reserve(id) == /\ owners = {}
               /\ owners' = owners \cup {id}
Next == \/ \E id \in {"A","B"} : Reserve(id)
        \/ UNCHANGED owners
Exclusive == Cardinality(owners) <= 1
====
