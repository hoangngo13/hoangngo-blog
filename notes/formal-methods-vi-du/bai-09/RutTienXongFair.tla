---- MODULE RutTienXongFair ----
EXTENDS Integers

(* --algorithm RutTienXongFair
variables so_du = 6;

define
  KhongAm == so_du >= 0                              \* safety: không bao giờ xấu
  XongHet == <>(\A i \in {3, 4}: pc[i] = "Done")     \* liveness: rồi mọi lệnh sẽ xong
end define;

fair process Lenh \in {3, 4}
begin
  XemVaTru:
    if so_du >= self then
      so_du := so_du - self;
    end if;
end process;

end algorithm; *)
\* BEGIN TRANSLATION (chksum(pcal) = "a1a42d36" /\ chksum(tla) = "384cc89f")
VARIABLES so_du, pc

(* define statement *)
KhongAm == so_du >= 0
XongHet == <>(\A i \in {3, 4}: pc[i] = "Done")


vars == << so_du, pc >>

ProcSet == ({3, 4})

Init == (* Global variables *)
        /\ so_du = 6
        /\ pc = [self \in ProcSet |-> "XemVaTru"]

XemVaTru(self) == /\ pc[self] = "XemVaTru"
                  /\ IF so_du >= self
                        THEN /\ so_du' = so_du - self
                        ELSE /\ TRUE
                             /\ so_du' = so_du
                  /\ pc' = [pc EXCEPT ![self] = "Done"]

Lenh(self) == XemVaTru(self)

(* Allow infinite stuttering to prevent deadlock on termination. *)
Terminating == /\ \A self \in ProcSet: pc[self] = "Done"
               /\ UNCHANGED vars

Next == (\E self \in {3, 4}: Lenh(self))
           \/ Terminating

Spec == /\ Init /\ [][Next]_vars
        /\ \A self \in {3, 4} : WF_vars(Lenh(self))

Termination == <>(\A self \in ProcSet: pc[self] = "Done")

\* END TRANSLATION 

====
