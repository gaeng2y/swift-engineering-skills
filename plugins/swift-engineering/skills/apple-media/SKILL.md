---
name: apple-media
description: "Implement PhotosPicker, PhotoKit access, image processing, or AVFoundation capture/playback with correct permissions and bounded memory."
---

# Apple Media

## Identify the media lifecycle
Trace acquisition, authorization, local representation, conversion, upload/playback, and cleanup. Distinguish a picker selection from ongoing photo-library permission and read access from add-only access.

## Preserve correctness
- Prefer system pickers when they meet the selection requirement. Handle limited access, denial, cancellation, and cloud-only assets explicitly.
- Do not assume callback order, a single callback, or immediate local availability. Associate each async result with its source identifier and cancellation state.
- Keep temporary files until every consumer and retry has finished. Copy provider-owned temporary representations before their valid lifetime ends when needed.
- Bound concurrent decoding/conversion. Preserve orientation, color space, alpha, metadata, and output dimensions according to the requested operation.
- Distinguish image points from pixels and set renderer scale deliberately. Do not increase pixel count accidentally when re-encoding an image.
- For capture, inspect device capabilities and configure the session outside UI-blocking paths using a consistent isolation domain. Handle interruptions, authorization changes, and device availability.
- Keep AVPlayer observers/time observers balanced with cleanup; preserve playback and audio-session ownership across presentation changes.

## Validation
Test large images, rotated assets, cloud downloads, cancellation, limited permission, memory pressure, and repeated presentation. Validate capture and Live Photo behavior on supported hardware; a thumbnail or successful file write is not playback proof.

## Primary reference

[Apple Media documentation](https://developer.apple.com/documentation/photokit). Verify API availability against the project's SDK and deployment target before adopting newer APIs.
