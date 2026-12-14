# Reservation design review

Both valid designs isolate transition rules in one owner. The entity design keeps the invariant with the reservation and delegates from the service. The service design centralizes policy and keeps the state representation small. Under the specified single-reservation, single-thread workload both confirm and cancel perform constant work with constant auxiliary storage. Moving ownership alone does not establish a weakness.

The flawed design explicitly allows revival, contradicting terminal cancellation. Both action sequences demonstrate this user-design failure. Its constant-cost claim remains accurate. No concurrency claim was tested.

The policy-only submission identifies a potential responsibility boundary. Execution status is not_executed because no executable design was supplied. Costs remain not_assessable because policy and representation are unspecified.
