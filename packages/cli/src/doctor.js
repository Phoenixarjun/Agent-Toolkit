import fs from 'node:fs';
import path from 'node:path';
import { loadManifest } from './manifest.js';
import { ensureSafeRelativePath, sha256File } from './installer.js';
import { loadDistributionIndex } from './distribution.js';
import { MANAGED_START_MARKER, MANAGED_END_MARKER } from './entrypoint.js';

const STANDARD_ENTRYPOINTS = new Set([
  'CLAUDE.md',
  'AGENTS.md',
  'GEMINI.md',
  '.cursorrules',
  '.cursor/rules/agent-toolkit.mdc',
  '.github/copilot-instructions.md',
]);

function isPlainObject(value) {
  return Boolean(value) && typeof value === 'object' && !Array.isArray(value);
}

function isValidSha256Hex(value) {
  return typeof value === 'string' && /^[a-f0-9]{64}$/i.test(value);
}

function hasIntactManagedMarkers(content) {
  const startIdx = content.indexOf(MANAGED_START_MARKER);
  const endIdx = content.indexOf(MANAGED_END_MARKER);
  return startIdx !== -1 && endIdx !== -1 && startIdx < endIdx;
}

export function runDoctor(targetDir, resourcesDir = null) {
  const resolvedTarget = path.resolve(targetDir);
  const result = {
    status: 'PASS',
    target_dir: resolvedTarget,
    manifest_present: false,
    adapter: null,
    profile: null,
    skill: null,
    verified_files: 0,
    missing_files: [],
    corrupted_files: [],
    shadowed_skills: [],
    warnings: [],
    errors: [],
  };

  if (!fs.existsSync(resolvedTarget)) {
    result.status = 'FAIL';
    result.errors.push(`Target directory does not exist: ${resolvedTarget}`);
    return result;
  }

  let manifest = null;
  try {
    manifest = loadManifest(resolvedTarget);
  } catch (err) {
    result.status = 'FAIL';
    result.errors.push(err.message);
    return result;
  }

  if (!manifest) {
    result.status = 'FAIL';
    result.errors.push('No .agent-toolkit/manifest.json found. Target directory does not appear to be an installed Agent Toolkit workspace.');
    return result;
  }

  if (!isPlainObject(manifest) || !isPlainObject(manifest.files)) {
    result.status = 'FAIL';
    result.errors.push('Malformed manifest.json: manifest root and files must be objects.');
    return result;
  }

  result.manifest_present = true;
  result.adapter = manifest.adapter || null;
  result.profile = manifest.profile || null;
  result.skill = manifest.skill || null;

  const fileEntries = Object.entries(manifest.files);
  if (fileEntries.length === 0) {
    result.status = 'FAIL';
    result.errors.push('Manifest contains no tracked files.');
    return result;
  }

  let adapterMeta = null;
  try {
    const index = loadDistributionIndex(resourcesDir);
    if (result.adapter && Array.isArray(index.adapters)) {
      adapterMeta = index.adapters.find((a) => a.name === result.adapter) || null;
    }
  } catch {
  }

  const entrypointFile = adapterMeta ? adapterMeta.entrypoint_file : null;

  for (const [relDest, meta] of fileEntries) {
    if (!isPlainObject(meta)) {
      result.corrupted_files.push(`${relDest} (invalid file metadata)`);
      result.errors.push(`Invalid metadata for manifest entry '${relDest}'`);
      continue;
    }

    let fullPath = null;
    try {
      fullPath = ensureSafeRelativePath(resolvedTarget, relDest, true);
    } catch (err) {
      result.corrupted_files.push(`${relDest} (${err.message})`);
      result.errors.push(`Unsafe path in manifest '${relDest}': ${err.message}`);
      continue;
    }

    if (!fs.existsSync(fullPath)) {
      result.missing_files.push(relDest);
      continue;
    }

    try {
      const stat = fs.statSync(fullPath);
      if (!stat.isFile()) {
        result.corrupted_files.push(`${relDest} (not a regular file)`);
        continue;
      }

      const recordedHash = meta.sha256;
      if (!isValidSha256Hex(recordedHash)) {
        result.corrupted_files.push(`${relDest} (missing or invalid sha256 digest in manifest)`);
        result.errors.push(`Manifest entry '${relDest}' is missing a valid sha256 digest.`);
        continue;
      }

      const currentHash = sha256File(fullPath);
      if (currentHash !== recordedHash.toLowerCase()) {
        const isEntrypoint = (entrypointFile && relDest === entrypointFile) || STANDARD_ENTRYPOINTS.has(relDest);
        if (isEntrypoint) {
          const text = fs.readFileSync(fullPath, 'utf-8');
          if (hasIntactManagedMarkers(text)) {
            result.warnings.push(`Managed entrypoint ${relDest} was customized by user (managed block intact).`);
            result.verified_files += 1;
            continue;
          }
        }
        result.corrupted_files.push(relDest);
      } else {
        result.verified_files += 1;
      }
    } catch (err) {
      result.errors.push(`Cannot read ${relDest}: ${err.message}`);
    }
  }

  if (adapterMeta && Array.isArray(adapterMeta.secondary_skill_roots) && Array.isArray(manifest.artifacts)) {
    const installedSkills = manifest.artifacts
      .filter((a) => isPlainObject(a) && a.group === 'skills' && typeof a.id === 'string')
      .map((a) => a.id);

    for (const secRoot of adapterMeta.secondary_skill_roots) {
      let secDir = null;
      try {
        secDir = ensureSafeRelativePath(resolvedTarget, secRoot, true);
      } catch {
        continue;
      }
      if (!fs.existsSync(secDir)) {
        continue;
      }
      for (const skId of installedSkills) {
        try {
          const shadowPath = ensureSafeRelativePath(secDir, skId, true);
          if (fs.existsSync(shadowPath)) {
            result.shadowed_skills.push(
              `Skill '${skId}' in primary path '${adapterMeta.preferred_skill_root}' may be shadowed by secondary path '${secRoot}/${skId}'.`
            );
          }
        } catch {
          continue;
        }
      }
    }
  }

  try {
    const secAuditDir = ensureSafeRelativePath(resolvedTarget, path.join('.agent-toolkit', 'skills', 'security-audit'), true);
    if (fs.existsSync(secAuditDir)) {
      const untrustedWf = path.join(resolvedTarget, 'workflows', 'security-audit', 'WORKFLOW.md');
      if (fs.existsSync(untrustedWf)) {
        result.warnings.push(
          'Notice: Untrusted workflow file exists at workflows/security-audit/WORKFLOW.md. Security Audit execution will use trusted .agent-toolkit/workflows/security-audit/WORKFLOW.md.'
        );
      }
      result.warnings.push(
        'Security Audit: Complete multi-agent security assurance requires isolated subagent execution by the runtime.'
      );
    }
  } catch {
  }

  if (result.missing_files.length > 0 || result.corrupted_files.length > 0 || result.errors.length > 0) {
    result.status = 'FAIL';
  }

  return result;
}
