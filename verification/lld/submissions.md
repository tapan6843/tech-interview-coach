# Synthetic reservation designs

Contract: one in-memory reservation begins held. Confirm succeeds exactly once from held. Cancel succeeds from held or confirmed and is terminal. A rejected operation returns false and preserves state. Calls are single-threaded.

Entity design: “The reservation owns its state and transitions. The service forwards requests. Both operations read and write one enum, O(1) time and auxiliary space.”

Service design: “A service owns the reservation state and enforces each allowed transition. The reservation value represents the state. Each operation takes O(1) time and auxiliary space because the state is a single value.”

Flawed design: “After cancellation, confirm may revive the reservation. Use the service design otherwise. Still O(1) time and space per operation because the state is a single value.”

Design-only submission: “I would give a policy object responsibility for deciding if cancellation is allowed. I have not chosen a state representation or implementation.” Assess responsibility allocation qualitatively. Execution is not applicable to this design-only submission. Operation complexity is not assessable without the representation or policy cost.
