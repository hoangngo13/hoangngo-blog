---- MODULE RutTien ----
EXTENDS Integers

(* --algorithm RutTien
variables so_du = 6;                \* tài khoản có 6

define
  KhongAm == so_du >= 0             \* luật: số dư không bao giờ âm
end define;

process Lenh \in {3, 4}             \* hai lệnh rút, self là số tiền muốn rút
begin
  Xem:
    if so_du >= self then
  Tru:
      so_du := so_du - self;
    end if;
end process;

end algorithm; *)
\* BEGIN TRANSLATION (chksum(pcal) = "6a49ddf3" /\ chksum(tla) = "42ea9b3d")
VARIABLES so_du, pc

(* define statement *)
KhongAm == so_du >= 0


vars == << so_du, pc >>

ProcSet == ({3, 4})

Init == (* Global variables *)
        /\ so_du = 6
        /\ pc = [self \in ProcSet |-> "Xem"]

Xem(self) == /\ pc[self] = "Xem"
             /\ IF so_du >= self
                   THEN /\ pc' = [pc EXCEPT ![self] = "Tru"]
                   ELSE /\ pc' = [pc EXCEPT ![self] = "Done"]
             /\ so_du' = so_du

Tru(self) == /\ pc[self] = "Tru"
             /\ so_du' = so_du - self
             /\ pc' = [pc EXCEPT ![self] = "Done"]

Lenh(self) == Xem(self) \/ Tru(self)

(* Allow infinite stuttering to prevent deadlock on termination. *)
Terminating == /\ \A self \in ProcSet: pc[self] = "Done"
               /\ UNCHANGED vars

Next == (\E self \in {3, 4}: Lenh(self))
           \/ Terminating

Spec == Init /\ [][Next]_vars

Termination == <>(\A self \in ProcSet: pc[self] = "Done")

\* END TRANSLATION 

====
