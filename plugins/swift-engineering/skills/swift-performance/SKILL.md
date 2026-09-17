---
name: swift-performance
description: "Measure and fix Swift or SwiftUI CPU, memory, launch-time, scrolling, energy, or rendering regressions with Instruments evidence."
---

# Swift Performance

## Establish a baseline
Record the device, OS, build configuration, dataset, and repeatable interaction. Separate slow CPU work, main-thread blocking, memory growth, rendering hitches, and network latency before choosing a tool.

## Measure the suspected bottleneck
- Use Time Profiler for CPU samples, Allocations/Leaks and Memory Graph for object lifetimes, and appropriate Instruments tracks for SwiftUI updates and rendering.
- Reproduce representative release behavior on hardware. Debugger, sanitizer, and simulator overhead can distort comparisons.
- In SwiftUI, inspect identity and dependency changes before extracting views or adding Equatable. Avoid unstable identifiers and expensive sorting/formatting in body.
- Bound image decoding and concurrent work. Account for decoded pixel buffers rather than compressed file sizes when estimating memory.
- Audit task, timer, notification, and callback ownership before adding weak captures everywhere. Verify that cancellation actually stops the work retaining the owner.
- Add caching only after measuring repeated work; define invalidation, account isolation, and a memory bound.

## Verify the fix
Repeat the same workload and compare the relevant metric and user-visible behavior. Include the baseline, result, and measurement conditions. Static reasoning can identify a likely hot spot but cannot establish a speedup.

## Primary reference

[Swift Performance documentation](https://developer.apple.com/documentation/xcode/improving-your-app-s-performance). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
