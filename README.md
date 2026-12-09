# AI-Powered Advertisement Video Production

## Project Overview

This project is about producing **one professional advertisement video** using AI-assisted creative planning and programmatic video development.

The goal is to recreate the visual quality, presentation style, motion graphics, typography, and overall production quality of the provided reference video, using the materials supplied by the user.

**Important:** This is a one-time video production project, NOT a video editing application, SaaS platform, or reusable video generation tool.

The AI Coding Agent must analyze the reference video, understand the supplied materials, plan the scenes, write the necessary code, and render the final advertisement.

## 1. Primary Objective

Create a high-quality advertisement video using:

- User-provided video footage.
- Original photographs and images.
- Logo and branding assets.
- Written content and advertising information.
- Voiceover or recorded presenter footage.
- Reference video for visual inspiration.

The final video should look professionally designed, with polished motion graphics, smooth transitions, attractive typography, and carefully arranged visual elements.

The reference video is the primary visual direction. Do not assume its design style without examining its actual frames.

## 2. Production Philosophy

The entire video must be produced through coding.

Do not depend on manually editing the video in applications such as:

- Adobe After Effects
- Adobe Premiere Pro
- Adobe Illustrator
- Canva
- CapCut

These applications must not be required for the production workflow.

Instead, use code to create and control:

- Video composition
- Motion graphics
- Typography
- Text animations
- Shapes and graphic elements
- Backgrounds
- Visual effects
- Transitions
- Captions and subtitles
- Image animations
- Presenter positioning
- Scene timing
- Final rendering

AI should assist with creative decisions, content analysis, visual planning, and asset generation. The actual video composition must be implemented programmatically.

## 3. Recommended Technology Stack

### Core Development

| Technology | Purpose |
| --- | --- |
| JavaScript / TypeScript | Main programming language |
| React | Component-based video composition |
| Remotion | Programmatic video creation |
| HTML5 / CSS3 | Layout and visual styling |
| SVG | Vector graphics and motion elements |
| Canvas API | Custom graphical effects |
| Node.js | Development and rendering environment |
| FFmpeg | Video and audio processing |

### AI Integration

| Technology | Purpose |
| --- | --- |
| OpenAI API | Script analysis, scene planning, creative direction |
| Speech-to-Text API / Whisper | Voice transcription and timing |
| Image Generation API | Creating additional visual assets when needed |
| AI Background Removal / Segmentation | Separating the presenter from the background when required |

Choose the appropriate tools based on the actual production requirements. Do not add unnecessary dependencies.

## 4. Reference Video Analysis

Before writing the production code, carefully analyze the supplied reference video.

Study:

1. Overall visual composition.
2. Video aspect ratio and resolution.
3. Scene structure and pacing.
4. Typography and text placement.
5. Animation styles.
6. Transition techniques.
7. Background treatments.
8. Presenter positioning and movement.
9. Color combinations.
10. Use of photographs, illustrations, and graphic elements.
11. Audio, music, and sound effects.
12. Overall visual hierarchy.

Extract representative frames from the reference video when necessary.

Create a visual analysis document:

`docs/reference-analysis.md`

The document should describe the actual characteristics observed in the reference. Do not invent visual details or assume that every scene uses the same design treatment.

The objective is to reproduce its visual language and production quality while creating original compositions for the supplied advertising content.

## 5. User-Provided Materials

The user will provide the materials required for the advertisement.

Possible materials include:

- Presenter footage.
- Original photographs.
- Logo files.
- Brand colors.
- Custom fonts.
- Advertising copy.
- Scripts.
- Voice recordings.
- Background images.
- Reference videos.
- Additional visual references.

### Material Handling Rules

- Prioritize original user-provided materials.
- Never replace original photographs with unrelated AI-generated images.
- Do not alter logos or important brand elements unnecessarily.
- Preserve the authenticity of the presenter.
- Maintain the original identity and appearance of supplied subjects.
- Use AI-generated assets only when they add genuine value.
- Keep all assets organized and reusable within the project.

If essential information or materials are missing, ask the user instead of inventing them.

## 6. Creative Planning Workflow

Before implementation, complete the following stages.

### Stage 1: Material Research

Inspect all supplied files.

Identify:

- Available footage.
- Image dimensions and quality.
- Logo formats.
- Available fonts.
- Audio files.
- Advertising information.
- Reference video characteristics.

Create:

`docs/material-analysis.md`

### Stage 2: Script Analysis

Analyze the advertising script.

Identify:

- Main advertising message.
- Target audience.
- Important information.
- Emotional moments.
- Calls to action.
- Key phrases requiring visual emphasis.

Do not change important facts or advertising claims without user approval.

### Stage 3: Storyboard

Divide the advertisement into individual scenes.

For every scene, define:

- Scene number.
- Duration.
- Purpose.
- Voiceover or dialogue.
- On-screen text.
- Required assets.
- Presenter position.
- Background design.
- Motion graphics.
- Animation direction.
- Transition to the next scene.

Create:

`docs/storyboard.md`

### Stage 4: Visual Design System

Establish a consistent visual system based on the reference video and supplied brand materials.

Define:

- Color palette.
- Typography.
- Font hierarchy.
- Spacing system.
- Graphic language.
- Background treatments.
- Animation principles.
- Transition behavior.

Create:

`docs/design-system.md`

## 7. Programmatic Video Development

Build the advertisement as a collection of independent, reusable React/Remotion components.

Example components:

- `MainComposition`
- `Scene01`
- `Scene02`
- `Scene03`
- `PresenterLayer`
- `BackgroundLayer`
- `TypographyLayer`
- `ImageLayer`
- `ShapeLayer`
- `MotionGraphics`
- `CaptionLayer`
- `TransitionLayer`
- `AudioLayer`

The exact component structure should be determined by the storyboard.

### Animation Requirements

Use code to implement:

- Smooth entrance and exit animations.
- Position and scale animations.
- Opacity transitions.
- Masking and reveal effects.
- Kinetic typography.
- Animated SVG graphics.
- Shape transformations.
- Image movement.
- Layer-based compositions.
- Scene transitions.
- Timing synchronized with narration.

Avoid excessive animation. Every movement should support the message and visual storytelling.

### Presenter Footage

The presenter must remain a real person from the original supplied footage.

Do not replace the presenter with an AI avatar.

Depending on the footage, use:

- Original background footage.
- Programmatic cropping and positioning.
- Background removal.
- Segmentation.
- Masking.
- Layered composition.

Maintain natural appearance and appropriate proportions.

## 8. Audio Production

Use the supplied voiceover or original presenter audio whenever possible.

Implement:

- Audio synchronization.
- Appropriate volume levels.
- Noise reduction when necessary.
- Background music.
- Sound effects.
- Audio fades.
- Scene-based sound synchronization.

Background music and sound effects must not overpower speech.

Use only assets that are supplied by the user, properly licensed, or otherwise permitted for the intended use.

## 9. Typography and Font Support

Typography is a major part of the advertisement.

Support:

- Custom TTF and OTF fonts.
- Bangla Unicode fonts.
- English fonts.
- Multiple font weights.
- Text alignment.
- Line spacing.
- Letter spacing.
- Responsive text sizing.

Use the user's supplied fonts when available.

Ensure Bangla text renders correctly. Check conjunct letters, vowel signs, punctuation, and line breaks.

Do not convert Bangla Unicode text into an incompatible encoding.

## 10. Project Structure

Organize the project clearly.

Suggested structure:

```
advertisement-video/
│
├── public/
│   ├── assets/
│   │   ├── images/
│   │   ├── videos/
│   │   ├── audio/
│   │   ├── logos/
│   │   └── fonts/
│   │
│   └── generated/
│
├── src/
│   ├── components/
│   │   ├── Presenter/
│   │   ├── Typography/
│   │   ├── Graphics/
│   │   ├── Transitions/
│   │   └── Audio/
│   │
│   ├── scenes/
│   ├── compositions/
│   ├── animations/
│   ├── styles/
│   └── index.ts
│
├── docs/
│   ├── reference-analysis.md
│   ├── material-analysis.md
│   ├── storyboard.md
│   └── design-system.md
│
├── output/
│
├── package.json
├── tsconfig.json
└── README.md
```

Modify the structure when necessary, but keep source code, assets, documentation, and rendered output organized.

## 11. Video Specifications

Use the reference video to determine the appropriate production format.

If the user does not specify otherwise, use:

| Specification | Default |
| --- | --- |
| Resolution | 1080 × 1920 |
| Aspect Ratio | 9:16 |
| Frame Rate | 30 FPS |
| Format | MP4 |
| Video Codec | H.264 |
| Audio Codec | AAC |
| Quality | High |

Do not force these defaults if the reference or intended advertising platform requires another format.

## 12. Preview and Quality Control

Before final rendering, create a preview.

Check:

- Every scene against the storyboard.
- Text spelling and accuracy.
- Bangla font rendering.
- Presenter visibility.
- Image quality.
- Animation smoothness.
- Transition timing.
- Audio synchronization.
- Audio volume.
- Video resolution.
- Aspect ratio.
- Unwanted blank frames.
- Visual consistency.

Fix all significant issues before producing the final video.

Do not consider the project complete simply because the rendering process succeeds.

## 13. Final Deliverables

The project must produce:

1. Final advertisement video in MP4 format.
2. Complete source code.
3. All generated graphic assets.
4. Storyboard documentation.
5. Reference analysis.
6. Design system documentation.
7. Instructions for rendering the video again.

Save the final rendered video inside:

`output/final-advertisement.mp4`

## 14. Development Rules for the AI Coding Agent

Follow these instructions strictly:

1. This is a single advertisement production project.
2. Do not build a general-purpose video editor.
3. Do not build a SaaS platform or video generation application.
4. Do not create unnecessary user interfaces or dashboards.
5. Do not use manually edited video templates.
6. Implement the actual compositions and animations using code.
7. Analyze the reference video before designing scenes.
8. Use original user-provided materials as the primary assets.
9. Never invent advertising facts, names, prices, dates, or claims.
10. Keep the code modular and maintainable.
11. Use the appropriate tools for each production task.
12. Render and inspect the final output.
13. Fix errors instead of hiding or ignoring them.
14. Prioritize visual quality, storytelling, and professional execution.

## 15. Definition of Success

The project is successful when the final advertisement:

- Captures the visual quality and presentation style of the reference.
- Uses the supplied materials accurately.
- Has professional motion graphics and typography.
- Presents information clearly.
- Maintains smooth animation and transitions.
- Has synchronized and balanced audio.
- Looks polished and suitable for publication.
- Is produced through code rather than manual editing software.

**Final Mission:**

Analyze the reference video, research the supplied materials, develop a professional storyboard, implement every scene through code, and deliver one complete, polished advertisement video.

Do not build a tool. Build the video.
