# Independently derived from the supplied set contract

Each member occupies one distinct list position, with the inverse stored by value. Appending absent values preserves this correspondence. Deletion moves the former last member only when a gap remains and updates its inverse. Unsuccessful operations leave state unchanged. Thus a uniform bounded draw corresponds to exactly one member per possible index. A simple scan of a set to a random rank would also meet the stated behavioral contract.

Expected amortized constant time per operation under standard hashing and uniform random draws, with occasional linear resizing. Linear allocated storage in peak membership and constant output. Membership tests alone cannot establish uniformity.
