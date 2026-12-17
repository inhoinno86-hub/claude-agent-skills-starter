Title: [account] app crashes on home screen when signing back in right after closing account

## Environment
- OS: unknown
- App / runtime version: unknown (reporter believes latest, unverified)
- Account / data state: account closed immediately before signing back in

## Steps to reproduce
1. Close the account.
2. Sign back in with the same account right away.
3. Land on the home screen and observe the crash.

## Expected
Home screen loads after signing back in, or a clear message explains the account state.

## Actual
App crashes on the home screen with no error message shown.

## Frequency / scope
Sometimes — reported twice by one user; total attempts unknown. Who else is affected: unknown. Since when: unknown.

## Logs
No log captured yet. Next occurrence: capture the crash log / stack trace and the exact app version and OS, with account identifiers removed.

## Notes / guesses (unverified)
Timing ("right after closing") may matter — e.g. stale local state from the closed account. Unverified; needs a reproduction attempt with a test account.
