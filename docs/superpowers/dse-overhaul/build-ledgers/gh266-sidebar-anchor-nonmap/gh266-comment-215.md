The note is no longer damaged (#266, on `develop` `<SHA>`): pinning a `ds-feature` block that is only a reference, such as `@Ref.md`, is now refused with a Notice, and no `_dse_anchor` line is added.

Still open here: making such a block pinnable. The suggested fix above still applies (find the block by its text, as `ds-scc` does).
