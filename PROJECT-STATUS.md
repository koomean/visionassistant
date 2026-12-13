# LunaV project status

**LunaV 4.2.0 (build 10)** is the current research build for iPhone and requires iOS 27.0 or later. The source release was published on **13 December 2026** in Thailand.

## What changed in 4.2.0

- **Ask about the same object.** After LunaV identifies an object, you can ask how far away it is and then request centimetres. When several objects match, LunaV asks you to specify a side or colour.
- **Measure from the camera to the object.** LunaV checks several points on the object’s surface to limit interference from the background. It handles requests for an object’s dimensions separately. You can calibrate the same camera and depth source with reference measurements taken at several distances.
- **Read printed prices and times.** LunaV uses Apple Vision OCR to check prices, complete times and time ranges against the text in the photo. Focused Thai summaries keep related lines together.
- **Reduce repeated work.** Apple Dictation starts preparing first. Questions about the same photo can reuse its scanned text. On phones that use Depth Anything 3, LunaV can ask for clarification before estimating depth. Large model loads use the memory budget iOS reports.

[Try the workflow in the web demo](demo.html) · [See how the app works](lunavision-architecture.html)

<!-- section:test-results -->

## Latest test results

On **13 December 2026**, focused Swift tests for the 4.2.0 source ran on an **Apple Silicon Mac** with simulated inputs. **82 of 82 cases passed** across the two groups below.

| Test group | Passed | What it covered |
| --- | ---: | --- |
| Distance and calibration | **64/64** | Matching the right object, rejecting ambiguous targets and background readings, checking surface samples, and combining calibration samples. |
| Printed text and summaries | **18/18** | 15 checks for finding printed text, including prices and full time ranges, and 3 checks for summaries that keep related text together. |

These tests cover the Swift logic for the listed cases. Camera, microphone and LiDAR performance on a physical iPhone, plus extended memory and battery comparisons for build 10, are pending.

<!-- section:releases -->

## Source releases

- **LunaV 4.2.0 (build 10).** Open the source in Xcode 27.1 or later. Follow the app README to prepare the models and configure signing. [Release notes](https://github.com/koomean/visionassistant/releases/tag/v4.2.0-source) · [Source ZIP](https://github.com/koomean/visionassistant/releases/download/v4.2.0-source/LunaV-4.2.0-source.zip) · [SHA-256 checksum](https://github.com/koomean/visionassistant/releases/download/v4.2.0-source/SHA256SUMS.txt)
- **LunaV Lite 4.2.0 (build 9).** The separate edition for iPhone and iPad requires iOS or iPadOS 27.0 or later. [LunaV Lite](lite.html) · [Lite source release](https://github.com/koomean/visionassistant/releases/tag/v4.2.0-lite)
