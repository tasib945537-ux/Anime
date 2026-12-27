# Free-first production pipeline

## Software
- Blender: 3D modeling, rigging, animation, lighting and rendering.
- Kdenlive: video editing and assembly.
- Audacity: dialogue cleanup and sound editing.
- Git LFS or GitHub Releases: store large approved media files; do not commit large raw renders directly to normal Git history.

## Workflow per shot
1. Lock the Bengali screenplay and shot list.
2. Create/reuse consistent character models and wardrobe.
3. Build one location at a time.
4. Animate blocking first, then facial acting, cloth and camera.
5. Record or synthesize Bengali dialogue and verify pronunciation.
6. Add ambience and foley; keep music off unless later explicitly approved.
7. Render a low-resolution preview, review continuity, then render final quality.
8. Assemble shots and export a reviewed episode.

## AI services and cost policy
- Do not call paid video or voice generation without explicit approval.
- The connected fal account reported no free models available at the time checked.
- The connected Runway workspace reported Free plan and 0 credits.
- Creative Claw's previously estimated 5-second video job cost 80 credits, so it is not part of this free workflow.

## Hardware and practical limits
Free software does not mean unlimited compute. A full 18–22 minute 3D episode requires many shots, assets, voice tracks and substantial rendering time. GitHub-hosted runners are suitable only for small automated tests/previews, not a reliable free full-episode render farm.
