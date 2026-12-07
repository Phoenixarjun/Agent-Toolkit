import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { mergeManagedEntrypointFile } from './entrypoint.js';
import { loadManifest, saveManifest, createInitialManifest } from './manifest.js';
import { findResourcesDir } from './distribution.js';

const VALID_CONFLICT_POLICIES = new Set(['abort', 'replace', 'keep']);

export function sha256Content(content) {
  const hasher = crypto.createHash('sha256');
  if (typeof content === 'string') {
    hasher.update(content, 'utf-8');
  } else {
    hasher.update(content);
  }
  return hasher.digest('hex');
}

export function sha256File(filePath) {
  const hasher = crypto.createHash('sha256');
  const buffer = fs.readFileSync(filePath);
  hasher.update(buffer);
  return hasher.digest('hex');
}

function isWithinResolvedRoot(candidate, root) {
  return candidate === root || candidate.startsWith(root + path.sep);
}

function resolveRealRoot(targetDir) {
  const resolved = path.resolve(targetDir);
  if (fs.existsSync(resolved)) {
    return fs.realpathSync(resolved);
  }
  return resolved;
}

export function ensureSafeRelativePath(targetDir, relPath, rejectSymlinks = false) {
  if (typeof relPath !== 'string') {
    throw new Error(`Invalid path type: expected string, got ${typeof relPath}`);
  }
  if (relPath.includes('\0')) {
    throw new Error('Invalid relative path: null byte rejected');
  }
  const trimmed = relPath.trim();
  if (!trimmed) {
    throw new Error('Invalid relative path: path cannot be empty');
  }

  if (trimmed.startsWith('/') || trimmed.startsWith('\\')) {
    throw new Error(`Path traversal detected: root-relative or absolute path '${relPath}'`);
  }
  if (path.isAbsolute(trimmed) || /^[a-zA-Z]:/.test(trimmed) || trimmed.startsWith('\\\\')) {
    throw new Error(`Path traversal detected: absolute or drive-qualified path '${relPath}'`);
  }

  const normalized = path.normalize(trimmed);
  const rawParts = trimmed.split(/[/\\]+/).filter(Boolean);
  const normParts = normalized.split(/[/\\]+/).filter(Boolean);
  for (const part of [...rawParts, ...normParts]) {
    if (part === '..' || part.startsWith('..')) {
      throw new Error(`Path traversal detected: '${relPath}' contains parent traversal component`);
    }
  }

  const resolvedTarget = resolveRealRoot(targetDir);
  const resolvedChild = path.resolve(resolvedTarget, normalized);

  if (!isWithinResolvedRoot(resolvedChild, resolvedTarget)) {
    throw new Error(`Destination path escapes target directory: '${relPath}'`);
  }

  let curr = resolvedTarget;
  for (const seg of normParts) {
    curr = path.join(curr, seg);
    let stat = null;
    try {
      stat = fs.lstatSync(curr);
    } catch (err) {
      if (err && err.code === 'ENOENT') {
        break;
      }
      throw new Error(`Unable to inspect path '${relPath}': ${err.message}`);
    }
    if (stat.isSymbolicLink()) {
      if (rejectSymlinks) {
        throw new Error(`Symlink rejected: '${relPath}' traverses or targets symbolic link '${curr}'`);
      }
      let realSegment = null;
      try {
        realSegment = fs.realpathSync(curr);
      } catch (err) {
        throw new Error(`Dangling or inaccessible symlink detected at '${curr}': ${err.message}`);
      }
      if (!isWithinResolvedRoot(realSegment, resolvedTarget)) {
        throw new Error(`Symlink escape detected: '${curr}' resolves outside target directory`);
      }
    }
  }

  if (fs.existsSync(resolvedChild)) {
    const realLeaf = fs.realpathSync(resolvedChild);
    if (!isWithinResolvedRoot(realLeaf, resolvedTarget)) {
      throw new Error(`Destination path escapes target directory via symlink: '${relPath}'`);
    }
  }

  return resolvedChild;
}

export function resolveConflictPolicy(options = {}) {
  if (options.force) {
    return 'replace';
  }
  const policy = options.onConflict === undefined || options.onConflict === null ? 'abort' : options.onConflict;
  if (typeof policy !== 'string' || !VALID_CONFLICT_POLICIES.has(policy)) {
    throw new Error(`Unsupported conflict policy '${policy}'. Valid policies: abort, replace, keep.`);
  }
  return policy;
}

export function planInstallation(targetDir, contract, options = {}) {
  const onConflict = resolveConflictPolicy(options);
  const existingManifest = loadManifest(targetDir);
  const existingFiles = existingManifest ? existingManifest.files || {} : {};

  const conflicts = [];
  const warnings = [];
  const filesToCreate = [];
  const filesToUpdate = [];
  const filesToKeep = [];

  const entrypointFile = contract.entrypoint ? contract.entrypoint.file : null;

  for (const fileItem of contract.files) {
    const relDest = fileItem.rel_destination;
    const destFull = ensureSafeRelativePath(targetDir, relDest, true);
    let exists = false;
    try {
      fs.lstatSync(destFull);
      exists = true;
    } catch (err) {
      if (!err || err.code !== 'ENOENT') {
        throw err;
      }
    }

    if (relDest === entrypointFile) {
      if (exists) {
        filesToUpdate.push({ ...fileItem, destFull, reason: 'MERGE_ENTRYPOINT' });
      } else {
        filesToCreate.push({ ...fileItem, destFull });
      }
      continue;
    }

    if (exists) {
      const isManaged = Boolean(existingFiles[relDest]);
      if (isManaged) {
        const currentHash = sha256File(destFull);
        const recordedHash = existingFiles[relDest].sha256;
        if (recordedHash && currentHash !== recordedHash) {
          const modMsg = `Locally modified managed file: ${relDest}`;
          warnings.push(modMsg);
          conflicts.push(modMsg);
          if (onConflict === 'replace') {
            filesToUpdate.push({ ...fileItem, destFull, reason: 'REPLACE_MODIFIED_MANAGED' });
          } else if (onConflict === 'keep') {
            filesToKeep.push({ ...fileItem, destFull, reason: 'KEEP_MODIFIED_MANAGED' });
          }
        } else if (onConflict === 'keep') {
          filesToKeep.push({ ...fileItem, destFull, reason: 'KEEP_MANAGED' });
        } else {
          filesToUpdate.push({ ...fileItem, destFull, reason: 'UPDATE_MANAGED' });
        }
      } else {
        const conflictMsg = `Pre-existing unmanaged file: ${relDest}`;
        conflicts.push(conflictMsg);
        if (onConflict === 'replace') {
          filesToUpdate.push({ ...fileItem, destFull, reason: 'REPLACE_UNMANAGED' });
        } else if (onConflict === 'keep') {
          filesToKeep.push({ ...fileItem, destFull, reason: 'KEEP_UNMANAGED' });
        }
      }
    } else {
      filesToCreate.push({ ...fileItem, destFull });
    }
  }

  return {
    targetDir: path.resolve(targetDir),
    contract,
    onConflict,
    conflicts,
    warnings,
    filesToCreate,
    filesToUpdate,
    filesToKeep,
  };
}

export function applyInstallation(targetDir, contract, options = {}) {
  const plan = planInstallation(targetDir, contract, options);

  if (plan.conflicts.length > 0 && plan.onConflict === 'abort') {
    const err = new Error(
      `Cannot apply installation due to ${plan.conflicts.length} conflict(s):\n` +
      plan.conflicts.map((c) => `  - ${c}`).join('\n') +
      '\nUse --force or --on-conflict {replace,keep} to resolve.'
    );
    err.conflicts = plan.conflicts;
    throw err;
  }

  const resourcesDir = findResourcesDir(options.resourcesDir);
  let manifest = loadManifest(targetDir);
  if (!manifest) {
    manifest = createInitialManifest(contract, plan.onConflict);
  } else {
    manifest.installed_at = new Date().toISOString();
    manifest.adapter = contract.adapter;
    manifest.conflict_policy = plan.onConflict;
    if (contract.capability.type === 'profile') {
      manifest.profile = contract.capability.id;
    } else {
      manifest.skill = contract.capability.id;
    }
    const existingArtKeys = new Set((manifest.artifacts || []).map((a) => `${a.group}:${a.id}`));
    for (const art of contract.resolvedArtifacts || []) {
      const k = `${art.group}:${art.id}`;
      if (!existingArtKeys.has(k)) {
        manifest.artifacts.push(art);
        existingArtKeys.add(k);
      }
    }
  }

  const keepSet = new Set(plan.filesToKeep.map((item) => item.rel_destination));
  const backupStamp = new Date().toISOString().replace(/[-:]/g, '').replace(/\.\d+Z$/, 'Z');
  const backupRelRoot = path.join('.agent-toolkit', 'backups', backupStamp);

  const backups = [];
  const backedUpPairs = [];
  const created = [];
  const createdAbsPaths = [];
  const updated = [];

  const entrypointFile = contract.entrypoint ? contract.entrypoint.file : null;

  try {
    for (const item of contract.files) {
      const relDest = item.rel_destination;
      if (keepSet.has(relDest)) {
        continue;
      }

      const destFull = ensureSafeRelativePath(targetDir, relDest, true);
      const parentDir = path.dirname(destFull);
      fs.mkdirSync(parentDir, { recursive: true });

      let fileContent = null;
      let fileHash = null;
      const exists = fs.existsSync(destFull);

      if (exists && plan.onConflict === 'replace') {
        const backupRel = path.join(backupRelRoot, relDest);
        const backupFull = ensureSafeRelativePath(targetDir, backupRel, true);
        fs.mkdirSync(path.dirname(backupFull), { recursive: true });
        fs.copyFileSync(destFull, backupFull);
        backedUpPairs.push({ orig: destFull, backup: backupFull });
        backups.push(backupRel.split(path.sep).join('/'));
      }

      if (relDest === entrypointFile) {
        const existingText = exists ? fs.readFileSync(destFull, 'utf-8') : null;
        const isCursor = contract.adapter === 'cursor';
        fileContent = mergeManagedEntrypointFile(existingText, contract.entrypoint.managedBlock, isCursor);
        fileHash = sha256Content(fileContent);
        fs.writeFileSync(destFull, fileContent, 'utf-8');
        if (exists) {
          updated.push(relDest);
        } else {
          created.push(relDest);
          createdAbsPaths.push(destFull);
        }
      } else {
        if (item.content !== undefined && item.content !== null) {
          fileContent = item.content;
          fileHash = sha256Content(fileContent);
        } else if (item.source_path) {
          const srcFull = ensureSafeRelativePath(resourcesDir, item.source_path, true);
          if (!fs.existsSync(srcFull)) {
            throw new Error(`Package resource missing: ${item.source_path}`);
          }
          fileContent = fs.readFileSync(srcFull);
          fileHash = sha256Content(fileContent);
        } else {
          throw new Error(`File specification for ${relDest} has neither content nor source_path`);
        }

        if (exists) {
          updated.push(relDest);
        } else {
          created.push(relDest);
          createdAbsPaths.push(destFull);
        }

        fs.writeFileSync(destFull, fileContent);
      }

      manifest.files[relDest] = {
        sha256: fileHash,
        source: item.source_path || null,
        adapter_specific: Boolean(item.is_adapter_specific),
      };
    }

    manifest.backups = (manifest.backups || []).concat(backups);
    saveManifest(targetDir, manifest);
  } catch (err) {
    for (const createdPath of createdAbsPaths.reverse()) {
      try {
        if (fs.existsSync(createdPath)) {
          fs.unlinkSync(createdPath);
        }
      } catch {
      }
    }
    for (const pair of backedUpPairs) {
      try {
        fs.copyFileSync(pair.backup, pair.orig);
      } catch {
      }
    }
    throw err;
  }

  return {
    status: 'SUCCESS',
    adapter: contract.adapter,
    capability: contract.capability,
    createdFiles: created,
    updatedFiles: updated,
    backups,
    manifest,
  };
}
