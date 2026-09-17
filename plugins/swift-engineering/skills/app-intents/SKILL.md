---
name: app-intents
description: "Expose existing app actions and entities to Shortcuts, Siri, Spotlight, or interactive widgets using App Intents."
---

# App Intents

## Map an existing action
Locate the app operation, authorization checks, entity identifiers, and data store. Check SDK availability and whether execution belongs to the app or an extension. Do not assume the UI or an in-memory singleton exists when the system invokes an intent.

## Implement the contract
- Keep AppIntent.perform thin: resolve parameters, validate current access, call the shared operation, and return a meaningful result or error.
- Model persistent concepts as AppEntity with stable identifiers and display representations. EntityQuery must resolve saved identifiers, including after app relaunch.
- Treat missing, deleted, and unauthorized entities as normal resolution failures. Suggested entities must respect the current account and permissions.
- Make repeated invocation safe where possible. Do not assume an action runs only once or that opening the app guarantees completion.
- Use the platform's confirmation and authentication mechanisms for consequential actions as appropriate to the operation.
- Localize intent titles, parameters, summaries, and result dialogs. Inspect target membership so types are available in each process that uses them.

## Validation
Run through Shortcuts or the intended system surface with the app closed, missing entities, signed-out state, and repeated execution. Unit-test the shared operation independently. Widget interaction requires testing the extension as well as the app.

## Primary reference

[App Intents documentation](https://developer.apple.com/documentation/appintents/entityquery). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
