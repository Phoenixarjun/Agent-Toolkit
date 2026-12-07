import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const binPath = path.resolve(__dirname, '../bin/agent-toolkit.js');

function runCli(args) {
  try {
    const stdout = execFileSync(process.execPath, [binPath, ...args], {
      encoding: 'utf-8',
      stdio: ['ignore', 'pipe', 'pipe'],
    });
    return { status: 0, stdout, stderr: '' };
  } catch (err) {
    return {
      status: err.status ?? 1,
      stdout: err.stdout || '',
      stderr: err.stderr || '',
    };
  }
}

test('CLI propagates non-zero exit code on failing doctor, conflicted plan, and unknown commands', () => {
  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'atk-cli-exit-'));
  try {
    const docFail = runCli(['doctor', '--into', tmpDir]);
    assert.equal(docFail.status, 1);

    const unknownCmd = runCli(['does-not-exist']);
    assert.equal(unknownCmd.status, 1);

    const conflictTarget = path.join(tmpDir, '.claude', 'skills', 'code-review', 'SKILL.md');
    fs.mkdirSync(path.dirname(conflictTarget), { recursive: true });
    fs.writeFileSync(conflictTarget, 'existing', 'utf-8');

    const planConflict = runCli(['plan', '--skill', 'code-review', '--adapter', 'claude-code', '--into', tmpDir]);
    assert.equal(planConflict.status, 1);
  } finally {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
});

test('CLI rejects invalid --on-conflict values and missing option arguments', () => {
  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'atk-cli-args-'));
  try {
    const invalidPolicy = runCli([
      'install',
      '--skill',
      'code-review',
      '--adapter',
      'claude-code',
      '--into',
      tmpDir,
      '--on-conflict',
      'rename',
    ]);
    assert.equal(invalidPolicy.status, 1);

    const missingArg = runCli(['install', '--skill']);
    assert.equal(missingArg.status, 1);

    const unknownFlag = runCli(['list', '--bogus-flag']);
    assert.equal(unknownFlag.status, 1);
  } finally {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
});
