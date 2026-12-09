# AI Video Studio

**AI-powered presenter video production system**  
AI Video Studio is designed to turn presenter recordings, scripts, brand assets, and optional references into polished motion-graphics videos—with the presenter’s original identity, voice, expressions, and movement preserved.

> **Project status:** This repository currently contains source media files only. The application, processing pipeline, and rendering workflow described below are the project specification and roadmap; they are not yet implemented. No AI processing or rendering is performed by the repository at this stage.

## Vision

Build a professional automated production system—not a generic AI video generator or a flattened template. AI should assist with transcription, analysis, story planning, and supporting asset creation. **Remotion** should provide deterministic composition and animation, and **FFmpeg** should handle media processing. Users retain control over creative choices and approve the result before final export.

The primary output is vertical social video (9:16), with a clean, modern, premium visual style: presenter-focused composition, bold typography, a restrained blue-and-white palette, thoughtful negative space, smooth motion, and clear visual hierarchy.

## Goals

- Ingest presenter video, an optional script, brand assets, fonts, and reference media.
- Validate media and extract audio for transcription.
- Produce Bengali- and English-capable transcripts, captions, and scene plans.
- Identify key ideas and words, and propose useful visual directions and animation.
- Generate independently composable supporting assets—not complete flattened scenes.
- Support background removal or replacement while preserving the original presenter footage.
- Compose presenter footage, text, graphics, captions, transitions, and audio with reusable React/Remotion components.
- Provide an editable preview, project persistence, progress reporting, and verified MP4 export.
- Keep AI providers, media processing, UI, and rendering modular so providers can be changed independently.

## Planned technology

| Technology | Role |
| --- | --- |
| TypeScript and React | Application and reusable component architecture |
| Remotion | Frame-based video composition, preview, and rendering |
| Node.js | Backend orchestration and asynchronous processing jobs |
| FFmpeg | Audio extraction, media normalization, and supporting media operations |
| Whisper-compatible service | Speech recognition and timestamped transcription |
| OpenAI API | Optional script analysis and storyboard planning |
| Image generation provider | Optional, separately composable visual assets |
| CSS and SVG | Interface styling, vector graphics, and typography |
| PNG | Raster assets, including transparency where appropriate |

Provider integrations will be implemented through service modules. API credentials must remain server-side and must never be embedded in frontend bundles.

## Production workflow

1. **Create a project** — Provide a presenter recording and optionally a script, logo, brand colors, fonts, and reference images or video.
2. **Validate and prepare media** — Check supported formats and audio presence; preserve source files; use FFmpeg for audio extraction and required normalization.
3. **Transcribe** — Use a configured speech-recognition service to create Bengali or English transcript segments with timestamps where supported.
4. **Plan scenes** — Analyze the transcript to identify main ideas, meaningful scene boundaries, emphasized words, visual opportunities, and suitable animation. Avoid creating scenes only to increase animation frequency.
5. **Review the storyboard** — Validate structured output and allow the user to edit the plan before asset generation or rendering.
6. **Generate supporting assets** — Create independent icons, illustrations, graphics, or backgrounds with a consistent visual direction and brand palette. Use real text rendering for captions and typography; do not rely on image generation to render text.
7. **Prepare the presenter** — Allow a modular background-removal provider to support both green-screen and ordinary footage. Preserve the original recording and natural subject appearance.
8. **Compose and preview** — Use reusable Remotion components for scenes, presenter placement, graphics, typography, captions, transitions, and audio. Provide an editable preview for approval.
9. **Render and verify** — Render the selected export, verify that the output exists and is valid, then report completion. Never report success before validation.

Long-running work should use a job-based, asynchronous processing model with visible status, clear errors, and retryable failed steps. Completed steps and project data should be retained when later stages fail.

## Storyboard data model

A storyboard should be represented as validated structured data. The following is an illustrative shape, not a claim that a generator currently exists:

```json
{
  "project": "ai-video-studio",
  "scenes": [
    {
      "id": "scene-01",
      "start": 0,
      "end": 5,
      "dialogue": "আপনার ভিডিওকে আরও আকর্ষণীয় করুন।",
      "highlight_words": ["আকর্ষণীয়"],
      "visual_direction": "Presenter with bold animated typography",
      "graphics": [
        {
          "type": "decorative",
          "description": "Modern floating geometric elements"
        }
      ],
      "animation": {
        "type": "text-reveal",
        "intensity": "medium"
      },
      "transition": "smooth-slide"
    }
  ]
}
```

The eventual implementation should validate the schema before rendering and handle invalid AI output through bounded correction and validation attempts. Invalid output must not silently become a successful storyboard.

## Motion and composition

The planned reusable animation set includes text reveal, word pop, scale and slide transitions, floating graphics, animated shapes and lines, mask reveal, blur transition, parallax motion, image reveal, and infographic animation. Components should use Remotion's frame-based APIs so animation is deterministic during rendering, and expose configurable duration, delay, position, scale, opacity, easing, direction, and intensity.

Recommended default visual layer order:

1. Background
2. Decorative graphics
3. Supporting visuals
4. Presenter
5. Typography
6. Captions
7. Overlays and effects
8. Audio

Layers should have independent timing and positioning, with composition order configurable where needed. The presenter remains the primary focus; graphics and text should support the spoken content without creating clutter.

## Typography, captions, and audio

- Support Bengali Unicode and English text with custom TTF/OTF font uploads, regular and bold weights, and correct Bengali conjunct shaping.
- Provide responsive sizing, wrapping, alignment, line and character spacing, word highlighting, and text-reveal controls.
- Render captions as actual text (HTML/CSS or SVG), synchronized to transcript timing; support sentence-level captions and word-level highlighting.
- Preserve the presenter's original voice. Optional music and sound effects must be user-replaceable or disableable, properly licensed or user-provided, and mixed so they do not overpower speech.
- Provide clear handling for missing audio, unavailable fonts, and text overflow.

## Export defaults

| Setting | Default |
| --- | --- |
| Resolution | 1080 × 1920 |
| Aspect ratio | 9:16 |
| Frame rate | 30 FPS |
| Container | MP4 |
| Video codec | H.264 |
| Audio codec | AAC |
| Color | Standard SDR |
| Quality | High |

Landscape and square output are future extensions. A render is complete only after the generated file has been checked.

## Planned application areas

- **Projects:** Create/open projects, recent work, processing status, and export history.
- **Media input:** Presenter video, script, logo, fonts, brand settings, and reference assets.
- **AI analysis:** Transcript review, scene boundaries, storyboard editing, and visual directions.
- **Visual configuration:** Theme, brand colors, typography, presenter position, and animation intensity.
- **Preview:** Video playback, scene navigation, render progress, and validation feedback.
- **Export:** Resolution, frame rate, format, and final render controls.

The application UI should be minimal and professional, with a dark or neutral surface, blue accent, consistent spacing, restrained rounded elements, and clear hierarchy. This UI theme is separate from the configurable visual theme of exported videos.

## Proposed repository layout

The structure may be adjusted as implementation evolves, while keeping AI services, media processing, UI, and rendering separate.

```text
.
├── public/
│   ├── assets/                  # Graphics, icons, illustrations, backgrounds, fonts
│   └── audio/                   # Licensed or user-provided sound assets
├── input/                       # Local development media (not application source)
├── output/                      # Previews and final renders (generated)
├── projects/                    # Project data and references (generated/user data)
├── src/
│   ├── app/
│   ├── components/              # Presenter, typography, captions, graphics, audio
│   ├── animations/
│   ├── scenes/
│   ├── compositions/
│   ├── templates/
│   ├── ai/                       # Transcription, planning, assets, quality checks
│   ├── media/                    # Extraction, background removal, processing
│   ├── rendering/                # Remotion render and export orchestration
│   └── utils/
├── config/                       # Brand and video configuration
├── .env.example
├── package.json
├── tsconfig.json
└── README.md
```

Generated media, user uploads, and render outputs should not be committed unless there is a specific project need. Follow the repository's ignore and storage conventions as they are established.

## Configuration and security

No provider credentials are currently required by this source-media-only repository. When integrations are added, use environment variables on the server and commit only empty examples, for example:

```env
OPENAI_API_KEY=
IMAGE_GENERATION_API_KEY=
BACKGROUND_REMOVAL_API_KEY=
```

Only add variables for providers that are actually implemented. Never commit `.env` files or expose secrets to browser code. Missing or invalid configuration should produce an actionable error and should not be represented as a successful AI result.

## Development status and roadmap

This repository has not yet been initialized as a runnable React/TypeScript or Remotion application. Therefore there are currently no installation, development-server, test, or render commands to document. The following milestones define the intended implementation sequence:

### Phase 1 — Core video engine

- Initialize React, TypeScript, and Remotion.
- Build a vertical composition with presenter media, background, graphics, typography, and audio.
- Implement foundational frame-based animations and MP4 rendering.
- **Milestone:** Render a polished presenter-based video of approximately 20 seconds.

### Phase 2 — AI integration

- Add speech recognition and transcript persistence.
- Implement scene analysis and validated storyboard data.
- Add synchronized captions and human review/editing.
- **Milestone:** Generate a reviewable video plan from presenter footage.

### Phase 3 — AI visual assets

- Integrate an image-generation provider behind a modular service.
- Generate independently composable graphics and maintain visual consistency.
- **Milestone:** Use generated supporting assets in reviewed compositions.

### Phase 4 — Presenter automation

- Add a provider interface for background removal and replacement.
- Support green-screen and ordinary backgrounds, positioning, scaling, and cropping.
- **Milestone:** Prepare presenter footage for composition without regenerating the subject.

### Phase 5 — End-to-end workflow

- Connect project management, asynchronous jobs, preview, quality checks, retries, and export verification.
- **Milestone:** Produce a complete reviewable video from footage and script with minimal manual editing.

After each milestone, test the work, verify an actual output, fix regressions, and update this documentation. Do not mark a feature complete when it is only a placeholder or simulated result.

## Reliability and quality requirements

The system should clearly handle unsupported formats, missing audio or assets, invalid credentials, rate limits, transcription and asset-generation failures, invalid storyboard data, rendering errors, and insufficient storage. Processing status should be visible; failed steps should be retryable without discarding completed work or project data.

Before approval, validate:

- Presenter visibility, natural appearance, synchronization, and crop.
- Composition, spacing, color consistency, and restrained visual hierarchy.
- Smooth, intentional motion and appropriate timing.
- Bengali and English typography, conjunct rendering, spelling, caption timing, and overflow.
- Requested dimensions, frame rate, valid MP4 output, audio/video synchronization, and referenced asset availability.

## Definition of done

The long-term product goal is for a user to create a project, upload real presenter footage, provide a script or request transcription, generate and edit a storyboard, create supporting graphics, configure presenter treatment and captions, preview the result, make adjustments, and export a verified professional MP4. Automation should reduce repetitive editing while preserving user approval and creative control.
