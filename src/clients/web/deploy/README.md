# LightMem-Omni Frontend Deployment

Publish the full `src/clients/web/dist/` directory behind Nginx. A single Vite build includes `/`, `/memories/`, `/history-demo/`, scenario videos and hashed assets.

## Build

```bash
cd src/clients/web
npm ci
npm test
npm run test:history
npm run build
```

If you need to point the frontend at a different backend, set `VITE_API_BASE_URL` before building:

```bash
VITE_API_BASE_URL=https://your-domain.example.com/api npm run build
```

On Windows PowerShell:

```powershell
$env:VITE_API_BASE_URL="https://your-domain.example.com/api"
npm run build
```

## Nginx Static Deployment

From `src/clients/web`, copy the generated files to the web root used by the [Nginx example](nginx-online-web.conf.example).

```bash
sudo mkdir -p /var/www/online_web
sudo rsync -a dist/ /var/www/online_web/
```

Set `server_name`, the web root, TLS, and proxy settings for your deployment before testing and reloading Nginx.

```bash
sudo cp deploy/nginx-online-web.conf.example /etc/nginx/conf.d/lightmem-omni.conf
sudoedit /etc/nginx/conf.d/lightmem-omni.conf
sudo nginx -t
sudo systemctl reload nginx
```

The example forwards `/api/` to `127.0.0.1:8000` and allows a 100 MiB request body, accommodating the backend's 95 MiB upload limit. Upload responses return a task receipt promptly; memory construction proceeds in the background.

Back up the existing web root before publishing. Copy hashed assets before updating entry HTML files, and preserve old hashed resources while existing browser tabs may still use them. The Docker frontend build also includes the sibling replay source and all three HTML entries.

## HTTPS Requirement

The example listens on HTTP port 80. To use a phone or glasses, serve the site through a TLS reverse proxy or configure Nginx with a certificate trusted by the device. Route both the frontend and `/api/` through the same HTTPS origin. Check `https://your-domain.example.com/api/ping` for `"status": "ok"`, then open `https://your-domain.example.com/#/collect` and allow camera and microphone access. Replace the example domain with yours. On the device, `localhost` refers to the device itself.

## Backend Requirements

Use a same-origin `/api/` proxy. For direct cross-origin requests, include the frontend origin in `EM2MEM_CORS_ORIGINS` on the backend.

Check the [API list by feature](../README.md#backend-apis) against the deployed `/api/openapi.json`. Verify the proxy with `GET /api/ping` and the Playground registry with `GET /api/v2/capabilities`.

Video uploads and text-memory imports return task receipts and build memory in
the background. Keep their session directories on persistent storage and retain
the configured LLM and text-embedding services. The import service recovers
queued/processing jobs when the API starts. The existing query workers serve
questions once the new session is ready.

After publishing, check all three HTML entries and the `/api/openapi.json`
capability response through the same public proxy. Use a saved session to check
video seeking, memory navigation, editing/rollback, and a JSON record download.
See the [frontend workflows](../README.md) and [import/export
contract](../../../backend/docs/memory_import_export.md) for file limits and task states.

## Troubleshooting

- If camera or microphone access is unavailable, check HTTPS and browser permissions.
- If API requests fail, check `VITE_API_BASE_URL`, Nginx proxy routing, backend availability, and backend CORS settings.
- If refreshing a frontend route returns 404, ensure Nginx uses `try_files $uri $uri/ /index.html;`.
- If static assets return 404, confirm that the contents of `src/clients/web/dist/` were copied to the configured web root.
- If upload, replay, import/export or compact task polling is unavailable, use the corresponding updated backend; copying frontend files does not install backend routes.
- Optional import/rename/export actions follow backend OpenAPI capabilities. They remain hidden if unsupported or capability discovery fails.

## Offline Browser Checks

Start at the repository root. Installing dependencies and Chromium requires network access.

```bash
cd src/clients/web
npm ci
npx playwright install chromium
npm run test:browser
```

These tests use local API fixtures and a generated video; they do not contact a model or require private sessions. FFmpeg must be on PATH. CI can set `LIGHTMEM_BROWSER_EXECUTABLE` to an existing compatible Chromium binary. Screenshots and generated media stay ignored under `src/features/video_replay/tests/artifacts/`.


## Optional public Playground

Build with `VITE_PUBLIC_PLAYGROUND=1 npm run build` and the same-origin default `/api`. Run a separate single-process platform with `LIGHTMEM_PUBLIC_PLAYGROUND=1`, its own database and media root, and a server-managed model. Configure credentials in the service environment only. Public inference is billed to the deployment and sampled media can be sent to the model provider. See the [backend guide](../../../backend/docs/platform_v2.md).

Include [`public-playground.http.conf`](public-playground.http.conf) in the Nginx http context and [`public-playground.locations.conf`](public-playground.locations.conf) in the HTTPS server. Adjust the allowed origin and Unix socket for your deployment. Keep the original v2 namespace behind authentication apart from health, capabilities and model compatibility. The ordinary HTTP example assumes trusted local access. Visitor cookies require HTTPS.

Only session endpoints use the visitor namespace. The gateway limits new sessions per IP and the API checks ownership for all session operations including event streams and media. The browser administrator toggle controls editing in the UI. Protect shared archive endpoints at the gateway according to your deployment's access policy.
