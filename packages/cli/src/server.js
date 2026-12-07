import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';

const MIME_TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.ico': 'image/x-icon',
};

const CSP_HEADER =
  "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; object-src 'none'; base-uri 'self'";

function isAllowedHostHeader(hostHeader, host, boundPort) {
  if (!hostHeader) {
    return true;
  }
  const normalized = hostHeader.trim().toLowerCase();
  return (
    normalized === `${host}:${boundPort}` ||
    normalized === `localhost:${boundPort}` ||
    normalized === host ||
    normalized === 'localhost'
  );
}

function sendText(res, status, text) {
  res.writeHead(status, {
    'Content-Type': 'text/plain; charset=utf-8',
    'X-Content-Type-Options': 'nosniff',
  });
  res.end(text);
}

export function startCompanionServer(appDir, options = {}) {
  const host = '127.0.0.1';
  const port = options.port === undefined || options.port === null ? 4173 : options.port;
  const resolvedRoot = path.resolve(appDir);

  if (!fs.existsSync(resolvedRoot)) {
    throw new Error(`Companion application directory not found: ${resolvedRoot}`);
  }
  const realRoot = fs.realpathSync(resolvedRoot);

  let activePort = port;
  const server = http.createServer((req, res) => {
    if (req.method !== 'GET' && req.method !== 'HEAD') {
      sendText(res, 405, 'Method Not Allowed');
      return;
    }

    if (!isAllowedHostHeader(req.headers.host, host, activePort)) {
      sendText(res, 403, 'Forbidden: Invalid Host header');
      return;
    }

    let reqPath = null;
    try {
      const parsedUrl = new URL(req.url || '/', `http://${host}:${activePort}`);
      reqPath = decodeURIComponent(parsedUrl.pathname);
    } catch {
      sendText(res, 400, 'Bad Request: Malformed URL');
      return;
    }

    if (reqPath.includes('\0')) {
      sendText(res, 400, 'Bad Request: Null byte rejected');
      return;
    }

    if (reqPath === '/' || reqPath === '') {
      reqPath = '/index.html';
    }

    const fullPath = path.resolve(realRoot, '.' + reqPath);

    if (!fullPath.startsWith(realRoot + path.sep) && fullPath !== realRoot) {
      sendText(res, 403, 'Forbidden: Access outside application root is prohibited');
      return;
    }

    let realFile = null;
    try {
      const lstat = fs.lstatSync(fullPath);
      if (lstat.isSymbolicLink()) {
        sendText(res, 403, 'Forbidden: Symbolic links are not served');
        return;
      }
      realFile = fs.realpathSync(fullPath);
    } catch (err) {
      if (err && err.code === 'ENOENT') {
        sendText(res, 404, 'Not Found');
        return;
      }
      sendText(res, 403, 'Forbidden');
      return;
    }

    if (!realFile.startsWith(realRoot + path.sep) && realFile !== realRoot) {
      sendText(res, 403, 'Forbidden: Access outside application root is prohibited');
      return;
    }

    let stat = null;
    try {
      stat = fs.statSync(realFile);
    } catch {
      sendText(res, 404, 'Not Found');
      return;
    }

    if (!stat.isFile()) {
      sendText(res, 404, 'Not Found');
      return;
    }

    const ext = path.extname(realFile).toLowerCase();
    const contentType = MIME_TYPES[ext] || 'application/octet-stream';
    res.writeHead(200, {
      'Content-Type': contentType,
      'Cache-Control': 'no-cache',
      'X-Content-Type-Options': 'nosniff',
      'Content-Security-Policy': CSP_HEADER,
    });

    if (req.method === 'HEAD') {
      res.end();
      return;
    }

    const stream = fs.createReadStream(realFile);
    stream.on('error', () => {
      if (!res.headersSent) {
        sendText(res, 500, 'Internal Server Error');
      } else {
        res.destroy();
      }
    });
    stream.pipe(res);
  });

  return new Promise((resolve, reject) => {
    server.on('error', (err) => {
      reject(err);
    });
    server.listen(port, host, () => {
      const addr = server.address();
      activePort = typeof addr === 'object' && addr ? addr.port : port;
      const url = `http://${host}:${activePort}/`;
      resolve({
        server,
        port: activePort,
        url,
        close: () => new Promise((res) => server.close(res)),
      });
    });
  });
}
