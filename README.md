<div align="center">

<img src="assets/favicon.svg" alt="LunaV logo" width="88">

# LunaV

**Current source releases**

[**LunaV 4.2.0 (build 10)**](https://github.com/koomean/visionassistant/releases/tag/v4.2.0-source) · [**LunaV Lite 4.2.0 (build 9)**](https://github.com/koomean/visionassistant/releases/tag/v4.2.0-lite)

### Ask about the world around you. Privately, on your iPhone.

**An experimental, on-device AI visual assistant** built to explore more accessible ways to understand photographs, read text, and estimate supported distances.

**No cloud AI API · Thai & English · SwiftUI · LiDAR + Depth Anything 3**

[**Explore the website**](https://lunavision.koomean.com/) · [**Try the interactive demo**](https://lunavision.koomean.com/demo.html) · [**Get the source**](https://github.com/koomean/visionassistant/releases) · [**Read the research status**](PROJECT-STATUS.md)

![Platform](https://img.shields.io/badge/Platform-iOS%2027%2B-1f3654?style=flat-square)
![SwiftUI](https://img.shields.io/badge/UI-SwiftUI-3274a1?style=flat-square)
![AI](https://img.shields.io/badge/AI-On--device-226b69?style=flat-square)
![Status](https://img.shields.io/badge/Status-Research%20prototype-c58a36?style=flat-square)
[![License](https://img.shields.io/badge/License-AGPL--3.0--or--later-374151?style=flat-square)](LICENSE)

</div>

---

## A visual assistant designed around simple interactions

LunaV explores a straightforward idea: **point your iPhone at something, ask a question, and hear an answer**—with image analysis performed on the device rather than sent to a cloud AI service.

It is a **research prototype**, not a certified accessibility or mobility product. Its answers and distance estimates can be incorrect, and it must **not** be used as a navigation aid or a substitute for a cane, guide dog, or other mobility support.

### See the interface

<div align="center">
  <img src="assets/app-v3-camera-en.webp" width="29%" alt="LunaV camera interface">
  &nbsp;
  <img src="assets/app-v3-answer-en.webp" width="29%" alt="LunaV answer interface">
  &nbsp;
  <img src="assets/app-v3-settings-en.webp" width="29%" alt="LunaV settings interface">
  <br>
  <sub>Interface previews from LunaV 3.0.0 (build 3) on iOS Simulator.</sub>
</div>

## What can LunaV do?

| Capability | How it works |
| --- | --- |
| **Ask about a scene** | Ask about a captured photo with Qwen3-VL-2B-Instruct through MLX/Metal. Follow up about a confirmed object in the same photo or clarify the side or colour when several objects match. |
| **Speak in Thai or English** | Hold the main button, speak in the selected Dictation language, and release to submit. |
| **Read printed text** | Apple Vision OCR can find details such as a price, expiry date, phone number, or opening time. LunaV checks printed times and ranges against the OCR text. If several areas match, name the area to continue on the same photo. |
| **Summarise text** | Summarise a selected text group or area using the recognised text. Focused Thai summaries keep related lines together. |
| **Check distance** | Use LiDAR depth captured with the photo or an estimate from Depth Anything 3 Metric (DA3). LunaV checks camera distance and object dimensions separately. Calibrate with measured samples at several distances for each camera and depth source. |
| **Hear the response** | Play answers using installed Apple system voices. Spoken text can switch between Thai and English when both voices are installed. |
| **Choose your language** | Switch the app interface between Thai and English independently of speech and voice settings. |

**Interaction tip:** Hold the centre button to capture and speak, then release to submit. A short tap captures a photo without recording speech. Voice questions have a two-minute recording limit.

## On-device by design

```text
                       AVFoundation
                     /              \
                  Photo       Voice recording
                     \        Apple Speech
                      \            |
                       Photo + question
                             |
        +--------------------+--------------------+
        |                    |                    |
   Visual questions      Text reading       Distance requests
   Qwen3-VL-2B           Apple Vision OCR    Rear LiDAR or
   MLX / Metal                               DA3 Metric
        |                    |                    |
        +--------------------+--------------------+
                             |
                   Answer in SwiftUI
                    AVSpeechSynthesizer
```

LunaV processes its core image, depth, OCR, question-transcription, and answer-generation tasks locally. **No cloud AI service or API key is required for those tasks.**

**Offline caveat:** Apple Dictation language assets or voices may need to be installed first. A fresh installation is therefore **not guaranteed to be fully usable offline immediately**. Temporary photos and audio may remain inside the app sandbox while their processing tasks finish.

## Choose a release

The repository's `main` branch contains the **project website**, documentation, and licensing notices. **The Xcode app source is distributed through GitHub Releases**, not directly in the root repository tree.

| | **LunaV 4.2.0 (build 10)** | **LunaV Lite 4.2.0 (build 9)** |
| --- | --- | --- |
| Focus | On-device visual question answering | A separate, lighter photo/text toolset |
| Device and OS | iPhone with iOS 27.0 or later | iPhone or iPad with iOS or iPadOS 27.0 or later |
| Core technology | Qwen3-VL-2B-Instruct, MLX/Metal, Apple Vision, LiDAR / DA3 Metric | Apple Vision and a compressed DA3 model |
| Source package | [`LunaV-4.2.0-source.zip`](https://github.com/koomean/visionassistant/releases/download/v4.2.0-source/LunaV-4.2.0-source.zip) | [`LunaV-Lite-4.2.0-source.zip`](https://github.com/koomean/visionassistant/releases/download/v4.2.0-lite/LunaV-Lite-4.2.0-source.zip) |
| Model setup | Prepare the model weights using `app/README.md` in the ZIP | The Xcode project includes the compressed Depth Anything 3 model |

Verify each ZIP with the `SHA256SUMS.txt` file from its release. Both packages contain Xcode projects for building from source. [LunaV release](https://github.com/koomean/visionassistant/releases/tag/v4.2.0-source) · [LunaV Lite release](https://github.com/koomean/visionassistant/releases/tag/v4.2.0-lite)

**LunaV Lite 4.2.0** adds a three-step guide on first launch. To import an image, open **Settings → Photo tools → Choose a photo**. Voice questions use English Apple Dictation when its language files are already on the device. [LunaV Lite website](https://lunavision.koomean.com/lite.html)

### Development requirements

- **LunaV** uses Xcode 27.1 or later. Prepare the model weights and use an iPhone with sufficient memory for the models.
- **LunaV Lite** uses Xcode 27 or later. Open `LunaV Lite.xcodeproj` and choose the **LunaV Lite** scheme.
- For installation on a physical device, choose a signing team in Xcode and enable Developer Mode.

See the edition-specific setup in each release archive and the [device compatibility guide](https://lunavision.koomean.com/devices.html).

## Research and testing

The focused tests for **LunaV 4.2.0 (build 10)** ran on an Apple Silicon Mac on **13 December 2026**.

| Test group | Passed | What was checked |
| --- | --- | --- |
| Distance and calibration | **64/64** | Automatic target distance, calibration, follow-up references, LiDAR sampling logic and object-surface selection. |
| OCR and summaries | **18/18** | Printed details and summaries assembled from recognised text. |

Voice and distance workflows also exercised simulated inputs. Physical iPhone measurements and extended memory and battery comparisons for this build are pending.

**[Read the full project status, methodology, and limitations →](PROJECT-STATUS.md)**

## Important limitations

- LunaV **does not provide safe navigation guidance**. Optional live obstacle haptics require supported rear LiDAR hardware and are **disabled by default**.
- OCR, generated answers, Dictation, and depth estimates may be wrong. A distance estimate describes a **captured moment**, not a continuously updated safe path.
- Photos from the library support image questions and OCR. Numeric distance readings require a supported camera capture with paired depth.
- Model performance, memory use, and feature availability vary by iPhone.
- The [interactive website demo](https://lunavision.koomean.com/demo.html) shows **prepared scenes and simulated responses**. It is not a live demonstration of the complete iPhone AI pipeline. Optional browser speech recognition may use an online service.

## Project website

The public website is a static GitHub Pages project, with English/Thai pages and documentation.

To preview it locally:

```bash
python3 -m http.server 8080
```

To regenerate documentation pages after modifying the Markdown sources or shared site header:

```bash
python3 scripts/render-docs.py
```

The site deploys from the root of `main`. Keep `CNAME` in place when publishing changes. The repository also includes a GitHub Actions workflow for Cloudflare cache purging after successful Pages builds.

Useful pages: [Website](https://lunavision.koomean.com/) · [Architecture](https://lunavision.koomean.com/lunavision-architecture.html) · [Device support](https://lunavision.koomean.com/devices.html) · [Project status](PROJECT-STATUS.md) · [Asset credits](ASSET-CREDITS.md)

<details>
<summary><strong>Implementation notes for developers</strong></summary>

- **Interface:** SwiftUI with a shared LunaVision/LunaV visual identity, language controls, accessible motion preferences, and on-device voice playback.
- **Speech** uses Apple's `SpeechAnalyzer` and `DictationTranscriber`. Choose the Dictation language separately from the app interface language.
- **Text:** Apple Vision recognises text. Question and reading tools can share OCR results for the same photo. Apple Natural Language helps select relevant passages for summaries.
- **Depth** uses rear LiDAR by default on supported cameras. You can choose DA3 for new captures and combine several measured calibration samples per camera and depth source.
- **Memory** management checks the memory available to the app before loading large models and releases idle model weights on lower-memory devices. The app may load a model again for the next question.
- **Website** motion uses `intro.js` and `motion.css`. The main scripts handle navigation and language preferences. Thai document sources are in `docs/th/`.

</details>

## ภาษาไทย

**LunaV คือแอปต้นแบบผู้ช่วยทำความเข้าใจภาพบน iPhone ที่ใช้ AI ประมวลผลภายในเครื่อง** สามารถถามเกี่ยวกับสิ่งที่อยู่ในภาพ อ่านและสรุปข้อความ รวมถึงประมาณระยะห่างจากภาพที่รองรับ โดยใช้ LiDAR หรือ Depth Anything 3 Metric ตามอุปกรณ์

- **ถามด้วยเสียง:** กดปุ่มกลางค้าง พูดภาษาไทยหรืออังกฤษตามภาษาที่เลือก แล้วปล่อยเพื่อส่งคำถาม
- **อ่านข้อความ:** ใช้ Apple Vision OCR และเลือกให้อ่านข้อความจากบริเวณต่าง ๆ ของภาพได้
- **ฟังคำตอบ:** ใช้เสียงอ่านที่ติดตั้งอยู่ใน iPhone
- **ความเป็นส่วนตัว:** ประมวลผล AI หลักในเครื่อง ไม่ต้องใช้ Cloud AI หรือ API Key
- **ข้อควรทราบ:** บางภาษาอาจต้องดาวน์โหลดไฟล์เสียงของ Apple ก่อนจึงจะใช้ Dictation แบบออฟไลน์ได้ และแอปยังเป็นต้นแบบวิจัย **ไม่ใช่เครื่องมือนำทางหรืออุปกรณ์ทดแทนไม้เท้าขาว**

**LunaV 4.2.0 (บิลด์ 10)** ถามต่อถึงวัตถุที่ยืนยันแล้วในภาพเดิมได้ เช่น หาขวดน้ำแล้วถามระยะเป็นเซนติเมตร แอปตรวจเวลาและช่วงเวลาจากข้อความในภาพ และรวมตัวอย่างปรับเทียบจากหลายระยะแยกตามกล้องและแหล่งข้อมูลระยะ ซอร์สรุ่นหลักใช้ Xcode 27.1 ขึ้นไปและต้องเตรียมไฟล์โมเดลก่อน [ดาวน์โหลดซอร์ส LunaV 4.2.0](https://github.com/koomean/visionassistant/releases/tag/v4.2.0-source)

**LunaV Lite 4.2.0 (บิลด์ 9)** ใช้ได้บน iPhone และ iPad ที่ใช้ iOS หรือ iPadOS 27 ขึ้นไป มีคู่มือเปิดแอป 3 ขั้นตอน และเลือกภาพได้ที่ **Settings → Photo tools → Choose a photo** ไฟล์ ZIP มีโปรเจกต์สำหรับ Xcode 27 ขึ้นไปและโมเดลระยะในชุดเดียวกัน [ดาวน์โหลดซอร์ส LunaV Lite 4.2.0](https://github.com/koomean/visionassistant/releases/tag/v4.2.0-lite)

**ผลทดสอบรุ่นหลัก** การทดสอบเฉพาะส่วนบน Mac ชิป Apple Silicon เมื่อ 13 ธันวาคม 2026 ผ่าน **64/64** รายการด้านวัดระยะและปรับเทียบ และ **18/18** รายการด้าน OCR และสรุปข้อความ ผลวัดระยะของบิลด์นี้บน iPhone จริงยังรอการทดสอบ [อ่านผลทดสอบภาษาไทย](docs/th/PROJECT-STATUS.md)

## Contributing and feedback

Interested in accessibility, on-device AI, SwiftUI, OCR, or depth estimation? **Feedback, reproducible bug reports, and suggestions are welcome.** Please check the existing documentation and [open an issue](https://github.com/koomean/visionassistant/issues) to start a discussion.

If this project is useful to your research or development, consider giving the repository a **Star ⭐** to help others discover it.

## License and credits

Copyright © 2026 **Wachirawich Kripindakul** ([@koomean](https://github.com/koomean)).

Unless otherwise noted, original work in this repository is licensed under **[AGPL-3.0-or-later](LICENSE)**. Commercial use is allowed when the license's conditions are followed. Permissions beyond AGPL may be available through a separately negotiated [commercial license](COMMERCIAL-LICENSE.md); that document alone is **not** a signed agreement.

Third-party models, libraries, fonts, and assets retain their respective licenses. The LunaV Lite source archive includes a compressed Depth Anything 3 model under Apache 2.0 with its own notices.

---

<div align="center">
  <strong>Built to explore more private, accessible interactions with on-device AI.</strong>
  <br>
  <sub>Research prototype · Release and test information reviewed 13 December 2026</sub>
</div>
