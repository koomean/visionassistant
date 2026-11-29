# LunaV project status

**LunaV 4.1.0 (build 9)** is the current research build and requires iOS 27.0 or later. The source was published on **30 November 2026** in Thailand. [Get the LunaV 4.1.0 source](https://github.com/koomean/visionassistant/releases/tag/v4.1.0-source).

## Latest test results

Build 9 ran on an **iPhone 17e Simulator with iOS 27.2** on **29 November 2026**. The latest run passed **325 of 325 tests**.

| Test group | Passed | What it covered |
| --- | ---: | --- |
| Unit tests | **322/322** | App logic, including text reading, printed details such as expiry dates, and answer speech. |
| Selected interface tests | **3/3** | Choosing an area in the same photo after a follow-up, reading a price from OCR, and reading a prominent label heading. |

The interface tests cover the three workflows listed above on a simulated device.

## What changed in 4.1.0

- **Ask for a specific detail.** You can ask for a printed price, expiry date, phone number, or opening time. If several areas match, say where to look, for example “on the right”. LunaV uses the same photo.
- **Choose a text group as soon as it appears.** You can choose a group while labels such as “menu” or “sign” are still being added. Follow-up questions use the selected group.
- **Read small print.** LunaV can try reading a smaller part of the original photo. If it cannot confirm a number, it asks for a closer photo.
- **Summarise what is printed.** Ask for a topic or request a general summary of the selected area. The summary uses the text in the photo and says when the requested detail is missing.
- **Listen to Thai and English in the same answer.** Printed numbers are kept. Reading can switch between Thai and English when both Apple system voices are installed.

[Try reading a label or summarising a menu in the web demo](demo.html).
