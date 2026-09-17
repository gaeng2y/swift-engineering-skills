---
name: xctest-ui-testing
description: "Write or debug XCTest UI automation, accessibility identifiers, launch-state isolation, and XCTest performance tests."
---

# XCTest UI and Performance Testing

## Choose the right test boundary
Use Swift Testing for unit/integration logic where appropriate; XCTest remains the tool for XCUITest and XCTest performance metrics. Keep established unit tests unless migration is requested.

## Deterministic UI tests
- Launch with explicit test arguments/environment and controlled test data. Keep reset/seeding hooks limited to a test configuration.
- Find elements by stable accessibility identifiers or semantic queries. Avoid positional indexes, translated labels, and coordinates when a semantic control exists.
- Wait for the exact state transition with bounded XCTest waits. A fixed sleep is neither a synchronization contract nor a reliable speed optimization.
- Assert the observable result of an action, not just that a button was tapped. For destructive operations use isolated test records.
- Keep permission handling explicit and scoped to the intended system alert. Do not add interruption handlers that accept arbitrary prompts.
- Capture the failure screenshot, hierarchy, logs, and xcresult when helpful. Retries may expose flakiness but do not fix it.

## Performance
Use the appropriate XCTMetric, consistent workload, and representative hardware. Compare like configurations and retain baseline context.

## Validation
Run the specific test on the selected destination and report its result. If only code inspection was possible, say the UI test was written but not run. Keep device-only behaviors separate from simulator coverage.

## Primary reference

[XCTest UI and Performance Testing documentation](https://developer.apple.com/documentation/xcode/adding-tests-to-your-xcode-project). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
