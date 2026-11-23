# Historical taxonomy editions

The current [data dictionary and domain rules](../../fpl_data_taxonomy.json)
document Touchline's historical research scope. The dictionary's edition number
is independent of the agent prototype number.

[Edition 1.0](schema-1.0/fpl_data_taxonomy.json) is preserved exactly, with a
[source-commit and fingerprint manifest](schema-1.0/manifest.json). It contained
the original pasted-example rows, sample-only validation findings and conditional
prediction guidance. Those findings are not observations about the active CSV.

The current edition retains the source-column meanings, including unused fields,
and identifies the narrower fields and positions used by the research app. The
runtime-consumed column order and raw position validation remain unchanged.
The updated [relocation manifest](../relocation_manifest.json) resolves the old
dictionary to this frozen copy, so restored historical checks still receive the
original definitions and evidence frame.

Agent workflow and model instructions remain in
[the specification](../../app/agent_spec.md) and the Python runner. The current
dictionary documents that contract but does not itself execute the model policy.
