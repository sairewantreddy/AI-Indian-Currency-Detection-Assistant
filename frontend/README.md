# AI Currency Assistant Frontend

## Run locally

1. Install Node.js (Node 20.19+ or 22.12+ recommended).
2. Open this folder in a terminal.
3. Install dependencies:

   ```bash
   npm install
   ```

4. Start the Vite development server:

   ```bash
   npm run dev
   ```

The frontend currently expects the FastAPI backend at `http://127.0.0.1:8000`, matching the existing project configuration in `src/App.jsx`.

## Design update

The visual layer was updated to match the supplied reference: warm off-white canvas, centered brown monospace title, rounded camera preview, softer neutral controls, and responsive spacing.

The React component and its existing state, API requests, polling, camera feed URL, start/reset handlers, and event logic were left unchanged. Only `src/App.css` and `src/index.css` were updated.

Dependencies are intentionally not bundled. Run `npm install` after extracting the ZIP so npm can install the correct native packages for your operating system.


## Layout update (v2)
The desktop layout now uses the full browser viewport with a two-column workspace: a large camera preview on the left and the assistant controls/status on the right. Desktop scrolling is disabled and the layout compacts for shorter browser heights. On narrow mobile screens, natural vertical scrolling is retained so controls remain usable.


## Camera preview visibility update

The live camera image now uses `object-fit: contain` rather than `cover`. This preserves the full camera frame, including the edges and any YOLO overlay text, instead of zooming and cropping the feed to fill the preview area. If the camera stream and preview box have different aspect ratios, subtle letterboxing will appear; that is intentional to keep the entire feed visible.

Only the camera image CSS was changed. React logic, camera URL, backend integration, controls, and dependencies are unchanged.
