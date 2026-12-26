`parseNegotiationData` is now removed on `develop`. Nothing a plugin user sees changes, and it is not in a release yet.

Reopen this if you disagree with one of these choices:

- Two tests and two other checks that only tested the deleted function are gone. The element's own tests already check the same bad blocks.
- The tests build their models with `new NegotiationData(parseYaml(source))`, not with the element's own `parse`. That way the check on the saved text does not depend on the code it checks.
- There is no CHANGELOG entry.

Commit: `a1e7fc3b` on `develop`.
