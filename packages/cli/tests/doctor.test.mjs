import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { fileURLToPath } from 'node:url';
import { applyInstallation } from '../src/installer.js';
import { runDoctor } from '../src/doctor.js';
import { loadContract } from '../src/distribution.js';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const distResourcesDir = path.resolve(process.env.AGENT_TOOLKIT_TEST_DIST || path.resolve(__dirname, '../../../dist/npm/cli'), 'resources');

test('doctor passes on freshly installed workspace', () => {
  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'atk-test-doc-'));
  try {
    const contract = loadContract('skill', 'code-review', 'claude-code', false, distResourcesDir);
    applyInstallation(tmpDir, contract, { resourcesDir: distResourcesDir });

    const doc = runDoctor(tmpDir);
    assert.equal(doc.status, 'PASS');
    assert.equal(doc.manifest_present, true);
    assert.ok(doc.verified_files >= 3);
    assert.equal(doc.missing_files.length, 0);
    assert.equal(doc.corrupted_files.length, 0);
    assert.equal(doc.errors.length, 0);
  } finally {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
});

test('doctor detects missing file and fails', () => {
  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'atk-test-doc-miss-'));
  try {
    const contract = loadContract('skill', 'code-review', 'claude-code', false, distResourcesDir);
    applyInstallation(tmpDir, contract, { resourcesDir: distResourcesDir });

    const fileToDelete = path.join(tmpDir, '.claude/skills/code-review/SKILL.md');
    fs.rmSync(fileToDelete);

    const doc = runDoctor(tmpDir);
    assert.equal(doc.status, 'FAIL');
    assert.ok(doc.missing_files.some((f) => f.includes('SKILL.md')));
  } finally {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
});

test('doctor detects corrupted or modified file and fails', () => {
  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'atk-test-doc-mod-'));
  try {
    const contract = loadContract('skill', 'code-review', 'claude-code', false, distResourcesDir);
    applyInstallation(tmpDir, contract, { resourcesDir: distResourcesDir });

    const fileToCorrupt = path.join(tmpDir, '.claude/skills/code-review/SKILL.md');
    fs.writeFileSync(fileToCorrupt, '# TAMPERED BY OUTSIDE PROCESS\n', 'utf-8');

    const doc = runDoctor(tmpDir);
    assert.equal(doc.status, 'FAIL');
    assert.ok(doc.corrupted_files.some((f) => f.includes('SKILL.md')));
  } finally {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
});

test('doctor rejects manifest path traversal and missing sha256 entries', () => {
  const baseDir = fs.mkdtempSync(path.join(os.tmpdir(), 'atk-test-doc-sec-'));
  const targetDir = path.join(baseDir, 'project');
  const outsideFile = path.join(baseDir, 'outside.txt');
  try {
    fs.mkdirSync(path.join(targetDir, '.agent-toolkit'), { recursive: true });
    fs.writeFileSync(outsideFile, 'SECRET_OUTSIDE', 'utf-8');
    const hash = '2b33d62b26e0c25c41aa8221e2b8868740e57f970577f809b3001616b80e1640';

    fs.writeFileSync(
      path.join(targetDir, '.agent-toolkit', 'manifest.json'),
      JSON.stringify({
        schema_version: '1.1.0',
        adapter: 'claude-code',
        files: { '../outside.txt': { sha256: hash } },
      }),
      'utf-8'
    );
    const traversalDoc = runDoctor(targetDir);
    assert.equal(traversalDoc.status, 'FAIL');
    assert.equal(traversalDoc.verified_files, 0);
    assert.ok(traversalDoc.errors.length >= 1);

    fs.writeFileSync(path.join(targetDir, 'file.txt'), 'hello', 'utf-8');
    fs.writeFileSync(
      path.join(targetDir, '.agent-toolkit', 'manifest.json'),
      JSON.stringify({
        schema_version: '1.1.0',
        adapter: 'claude-code',
        files: { 'file.txt': { sha256: '' } },
      }),
      'utf-8'
    );
    const hashlessDoc = runDoctor(targetDir);
    assert.equal(hashlessDoc.status, 'FAIL');
    assert.equal(hashlessDoc.verified_files, 0);
  } finally {
    fs.rmSync(baseDir, { recursive: true, force: true });
  }
});

test('doctor passes with warning when managed entrypoint is customized outside markers and detects shadowed skills', () => {
  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'atk-test-doc-ent-'));
  try {
    const contract = loadContract('skill', 'code-review', 'claude-code', false, distResourcesDir);
    applyInstallation(tmpDir, contract, { resourcesDir: distResourcesDir });

    const entryPath = path.join(tmpDir, 'CLAUDE.md');
    fs.appendFileSync(entryPath, '\n# Team Custom Notes\n', 'utf-8');

    const shadowDir = path.join(tmpDir, '.agents', 'skills', 'code-review');
    fs.mkdirSync(shadowDir, { recursive: true });

    const doc = runDoctor(tmpDir, distResourcesDir);
    assert.equal(doc.status, 'PASS');
    assert.ok(doc.warnings.some((w) => w.includes('CLAUDE.md')));
    assert.ok(doc.shadowed_skills.some((s) => s.includes('code-review')));
  } finally {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
});
