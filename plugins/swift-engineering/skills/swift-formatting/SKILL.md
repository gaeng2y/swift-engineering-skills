---
name: swift-formatting
description: "Implement locale-aware dates, numbers, currencies, measurements, parsing, and calendar arithmetic using Foundation FormatStyle."
---

# Formatting and Calendar Semantics

## Separate display from interchange
Determine whether the value is for localized UI, a machine protocol, storage, or comparison. Read the API contract before changing date formats or numeric precision.

## Decisions
- Use locale-aware FormatStyle for human-facing dates, numbers, currencies, and measurements where supported. Avoid assembling localized output from translated fragments.
- Use the protocol's exact format, locale, calendar, and time zone for interchange. A user's preferred format must not change a server payload.
- Treat a calendar day as a calendar concept. Use Calendar arithmetic for next day/month and day boundaries rather than adding a fixed number of seconds.
- Distinguish absolute instants, local wall times, and date-only values. Do not accidentally shift a birthday when converting between time zones.
- Choose Decimal and explicit rounding rules for monetary calculations when required by the domain; display formatting does not correct arithmetic errors.
- Validate parse failures and partial input explicitly. Do not silently replace invalid dates or amounts with the current date or zero.
- Reuse an appropriate formatter/style outside hot rendering paths, but do not share mutable formatter state unsafely across concurrent work.

## Validation
Test at least the relevant locale differences, negative/zero values, daylight-saving transitions, leap days, time-zone boundaries, and round-trip requirements. UI snapshots alone do not verify parsing or calendar semantics.

## Primary reference

[Formatting and Calendar Semantics documentation](https://developer.apple.com/documentation/foundation/formatstyle). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
