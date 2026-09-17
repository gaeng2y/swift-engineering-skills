---
name: background-execution
description: "Choose and implement BackgroundTasks, background URLSession transfers, and short background completion with expiration and recovery."
---

# Background Execution

## Select the system mechanism
Map the work to its trigger and lifetime: a file transfer, opportunistic refresh, deferred processing, or brief completion of foreground work. Check current API availability and entitlements. A Task, timer, or detached task does not grant background execution time.

## Execution contract
- Register BGTaskScheduler handlers at the required app lifecycle point and match identifiers to configuration. Surface scheduling failures without promising an exact run time.
- Treat earliestBeginDate as a lower bound, not an appointment. Save enough state to resume if the process never runs again.
- Set expiration handling before starting work, cancel cooperatively, and coordinate normal completion versus expiration so completion is reported once.
- Make retries idempotent or persist a checkpoint. Distinguish retryable transport failures from authentication or invalid input failures.
- Use a background URLSession for supported long-lived file transfers. Persist session/task identifiers and reconnect delegate events to the original operation after relaunch.
- Keep uploaded files available for the full transfer/retry lifetime. Do not delete a temporary file merely because scheduling succeeded.

## Validation
Exercise expiration, cancellation, relaunch, locked-device storage access, lost connectivity, and duplicate scheduling. Debugger-triggered execution proves handler behavior only; document real-device scheduling observations separately.

## Primary reference

[Background Execution documentation](https://developer.apple.com/documentation/backgroundtasks). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
