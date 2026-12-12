# Video assets for websites

Choose the output path from the actual need. A cinematic scene may need a generative video tool; product walkthroughs need accurate captured or authored UI; kinetic type, diagrams and logo reveals can use deterministic composition. Embedding an existing clip does not require regenerating it. A CSS animation in a webpage is not an exported video file.

## Plan the clip and its web placement

Record the purpose, duration, aspect ratio, target dimensions/frame rate, shot sequence, text-safe areas, audio intent, poster, loop requirement and fallback. Fit the story and pacing to the page's primary action. For image-to-video, inspect the source still and specify what must stay fixed, what moves and the intended camera motion. Keep brand marks and exact copy stable; composite them as controlled overlays when generation distorts them.

Select between:

| Path | Useful when | Required evidence |
| --- | --- | --- |
| Generative video | Scene, atmosphere, b-roll or stylized subject motion | A real playable output, temporal consistency and supported provider settings |
| Code-rendered composition | Product explainers, typography, diagrams or logo animation | Deterministic timeline, loaded fonts/assets, actual encoded export |
| Capture/edit existing footage | Demonstrating real product behavior or combining supplied media | Accurate source, crop, edit points and audio synchronization |
| Existing clip integration | Website already has an approved asset | Playback, poster, loading, controls and device fallback |

Use tools already available or the user's specified pipeline. Verify current provider/model availability when using external generation. Preserve returned job IDs and poll with bounded retries; a submitted job is not a finished clip. Record failed/blocked states and avoid duplicate billable submissions when a job can be resumed. No bundled video provider is implied by this playbook or the routing CLI.

## Produce and verify

For authored compositions, base frames on timeline time rather than uncontrolled random values or wall-clock timers. Wait for fonts and media before rendering. Inspect representative first/middle/last frames and continuous playback around cuts; a contact sheet cannot prove smooth motion. Render the selected composition and verify the actual file, dimensions, duration, frame rate, audio presence and codec using available media tools. For a loop, inspect the seam during playback. Preserve the chosen logo geometry and exact text through transitions.

For generated clips, check subject continuity, geometry, unnatural motion, flicker, unintended writing and changes to a product or brand. Record the chosen take and edits. Export a web delivery version and poster with an appropriate quality/size tradeoff; keep a master if needed. Do not claim audio quality from waveform or metadata alone when listening is unavailable.

## Integrate in the page

Distinguish decorative background from content video. Decorative backgrounds should not obscure copy or own the main interaction; provide a poster/static fallback, respect reduced motion and handle autoplay rejection. Avoid unsolicited audio playback. Meaningful content needs accessible controls and captions/transcript when required by its content. Check keyboard, mobile inline playback, aspect/crop, loading/error states and pause behavior. Keep essential information outside an autoplay-only clip. Use the project's delivery pipeline and test the resulting route; a valid local MP4 does not prove its deployed URL loads.

Follow the shared asset handoff in [Design assets](design-assets.md), adding timeline/prompt, provider/tool, export settings, poster and audio/caption paths. The current `learn` schema stores design directions, not video binaries or a general media database.

Exercise a real play/pause action against the delivered file and confirm playback time advances. Assert that the poster and explanatory text remain useful when the video request fails. When testing native controls, avoid hard-coded click coordinates across viewport sizes. Use accessible controls or check the actual browser interaction for each target. Keep a simple authored motion graphic distinct from a requested generative or cinematic video in the handoff.

For generated clips, retain the original output separately from web derivatives. Record the model or provider, prompt or input references, and any reproducible settings such as seed. Confirm the generated file exists and inspect representative decoded frames before transcoding. Preserve framing and retain meaningful audio or captions. A silent decorative or silent illustrative clip can use a separate poster and opt-in playback. Verify that the normal page actually requests the new video, rather than playing an older asset from cache or a fixture.
