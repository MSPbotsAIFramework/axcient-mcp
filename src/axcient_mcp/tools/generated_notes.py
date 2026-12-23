"""Per-tool wording and flags for the generated Axcient tools (read by generated.py)."""

NEVER_SERVED = frozenset()

# changes go through the client's once-only path: no retry, no redirect, unclear outcomes reported as unknown
WRITE_KWARGS = {}

# The one tool that returns a secret in plain text; every other tool withholds token fields.
PLAIN_SECRET_TOOLS = frozenset({"axcient_get_d2c_agent_token_by_client_and_vault_ids"})

PAGING_PARAMS = (("limit", "offset"), ("limit", "page"))

_WHAT = {
    "axcient_get_d2c_agent_token_by_client_and_vault_ids":
        "a new D2C agent token (token_id) for one vault of one client; anyone holding it can register a device to that client and vault",
}


def describe(op):
    what = _WHAT.get(op["name"])
    if what:
        return "Returns a password / secret in plain text: " + what + "."
    return op["summary"]


EFFECTS = {
    "axcient_get_d2c_agent_token_by_client_and_vault_ids":
        "Issues a new token in Axcient on every call and cannot be undone from here. The token is shown only in this answer and is not logged or kept by this server.",
    "axcient_set_threshold_by_vault_id":
        "Changes the vault's connectivity-alert threshold (replaces the value). Sending the same value again changes nothing more; undo by setting the old value.",
}
