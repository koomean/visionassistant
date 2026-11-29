# LunaV project status

**LunaV 4.0.0 (build 8)** is the current research build. The app targets iOS 27.0 or later. The source was published on 29 November 2026. [Get the LunaV 4.0.0 source](https://github.com/koomean/visionassistant/releases/tag/v4.0.0-source).

## Test results for 4.0.0

The runs below were recorded on **29 November 2026** for **build 8**.

### Distance on iPhone 14 Pro

One iPhone 14 Pro running iOS 27.2.1 compared **LiDAR** and **Depth Anything 3 Metric (DA3)**. Each pair used the same rear-camera photo and the same point in that photo. Both sources used a scale of 1.0.

| What was measured | LiDAR (cm) | DA3 (cm) |
| --- | ---: | ---: |
| Target object in photo 5 | 290.0 | 299.0 |
| Median at the centre of the frame across five photos | 230.5 | 230.0 |

The rows measure different points. The first answers a question about a specific object. The second summarises five readings at the centre of the frame. These values show how the sources compare in this scene. Absolute accuracy would need an independent measurement of the actual distance.

In the final corner check, the app was asked for a distance to an object at the lower right. Both sources reported that they could not find the object in the requested corner and left the distance blank.

### Focused tests on iPhone Simulator

The checks ran on an **iPhone 17e Simulator with iOS 27.2**. Each row is the latest run for the listed checks.

| Area | Passed | What was checked |
| --- | ---: | --- |
| Text reading | **39/39** | 36 unit tests and 3 screen tests, including reading a heading or a price and selecting a group of text. |
| Distance and conversation recovery | **34/34** | Checked corner matching for distance requests and how the conversation recovers from errors. |
| Selected-area summary | **1/1** | A screen-test rerun checked reading the top or bottom of a photo and then summarising the selected text. |

## What changed in 4.0.0

- **Take a photo or ask with your voice.** Tap the shutter to take a photo. Hold it to speak and release to send. The camera, photo picker and manual reading remain available during model preparation.
- **Read and summarise a selected area.** LunaV can read supported event dates and opening hours from a photo and ask which area you mean when several match. Summaries keep the printed wording, times and quantities. The complete recognised text is available to review.
- **Choose a distance point on the same photo.** If the app cannot match an object in a question, you can pick a point or use the left, centre or right shortcuts. When the question names a corner, the app only accepts matches in that corner.
- **Adjust DA3 calibration.** You can change or reset the scale while keeping the original valid depth samples.
