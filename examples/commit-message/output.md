fix(session): reject and delete expired sessions on load

Expired session rows were returned as valid, so a stale token kept
authenticating until some other code path noticed the expiry.
- Behavior change: load_session now returns None for expired tokens
  and deletes the row, so callers see the same result as an unknown token.
- Test evidence: new test_expired_session_is_rejected_and_deleted
  covers rejection + deletion. Test run not shown in the input diff,
  so pass/fail is not claimed here.
