# 👁️ AI Smart Camera & Vision Logger

An automated, edge-to-cloud computer vision application built in Python. This script interfaces directly with local camera hardware to capture real-time visual data, processes the frames using Google's Gemini 2.5 Flash Multimodal API, and generates localized text-to-speech (TTS) audio feedback alongside a structured offline database logbook.

---

## 💡 Real-World Problems Solved

This application moves beyond basic webcam streaming to solve two major structural problems:

1. **Assistive Accessibility Technology:** For visually impaired individuals, navigating physical spaces or reading text in real-time is a challenge. This project functions as an offline-to-online assistive tool that instantly digitizes visual surroundings into localized, spoken audio descriptions.
2. **Automated Surveillance Auditing:** Traditional security or monitoring systems capture video footage but require thousands of hours of manual human review to audit. This system completely automates environmental tracking by instantly generating structured text logs, timestamped images, and audio notes, creating a searchable data footprint without human intervention.

---

## Features

* **Real-Time Video Capture:** Interfaces natively with system webcams using OpenCV to stream and capture frames on demand.
* **Multimodal AI Analysis:** Leverages the Gemini 2.5 Flash API to perform contextual scene description and object identification.
* **Local Audio Synthesis:** Integrates `pyttsx3` to convert the AI's generated textual descriptions into offline spoken `.mp3` audio files.
* **Structured Markdown Auditing:** Automatically appends and formats every session into a centralized `AI_Vision_Logbook.md` file, mapping the exact timestamp, captured image, textual analysis, and audio output reference.

---

## 🛠️ Tech Stack

* **Language:** Python 3.x
* **Computer Vision:** OpenCV (`cv2`)
* **Artificial Intelligence:** Google Generative AI SDK (Gemini 2.5 Flash)
* **Text-to-Speech Engine:** `pyttsx3` (Offline TTS)

---

## 💻 How It Works

1. **Initialization:** The script boots up, establishes a stable connection to your local webcam hardware, and initializes the native TTS engine.
2. **User Trigger:** The application listens for a manual keyboard input (Spacebar) to instantly freeze and capture the active video frame.
3. **Payload Export:** The captured frame is temporarily written locally as a `.jpg` image file.
4. **API Communication:** The image payload is passed securely to the Gemini API alongside an optimized prompt instructing it to comprehensively describe the visual scene.
5. **Speech & Storage Pipeline:** 
   * The returned text string is passed to `pyttsx3` to read the AI's analysis aloud.
   * A separate `.mp3` file of this audio narration is permanently saved.
   * The timestamp, image link, text response, and audio link are appended cleanly into your local database file (`AI_Vision_Logbook.md`).

---

## 📋 Example Runtime Workflow

When executing the application, the underlying pipeline transitions through the following precise data states:

### 1. The Trigger Stage
* User opens the local environment and executes `python vision.py`.
* The camera viewfinder activates. The user holds a handwritten math formula up to the lens and strikes the **Spacebar**.

### 2. The AI & Media Generation Stage
* **Image Artifact Saved:** `frame_20260530_1400.jpg` is generated.
* **API Transaction:** The frame is evaluated via Gemini 2.5 Flash.
* **Audio Artifact Saved:** `narration_20260530_1400.mp3` is generated as the computer reads the solution out loud.

### 3. The Living Logbook Database (`AI_Vision_Logbook.md`)
The script immediately updates the core logbook with beautifully formatted Markdown code:

| Timestamp | Captured Frame | AI Contextual Analysis | Audio Playback |
| :--- | :--- | :--- | :--- |
| `2026-05-30 14:00:12` | ![Capture](frame_20260530_1400.jpg) | "The frame displays a sheet of paper containing a handwritten calculus problem evaluating a definite integral. The steps show the application of substitution rules leading to a final simplified evaluation." | [🔊 Listen to Log](narration_20260530_1400.mp3) |

---

## Project Structure & Output Artifacts

Your repository will organize files according to the following layout:

* **`vision.py`** — The primary Python source code handling the video loops, API requests, and file I/O operations.
* **`AI_Vision_Logbook.md`** — The living markdown database that logs your continuous history of image analysis.
* **`*.jpg` Files** — The captured visual frames saved automatically during your runtime sessions.
* **`*.mp3` Files** — The matching synthesized audio files containing the narration of each scene description.
