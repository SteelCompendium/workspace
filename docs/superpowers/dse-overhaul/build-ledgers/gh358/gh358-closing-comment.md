The leftover code and the comments that described it are now removed on `develop`. Nothing a plugin user sees changes, and it is not in a release yet.

The initiative tests now compare the parser with saved results from the old one, which is deleted. Reopen this if you would rather keep the old parser as a file only the tests use.

#371 covers `parseNegotiationData`, one more parser that only the tests call.

Commits: `4611e1a5` to `fa4dc3e2` (12) on `develop`.
