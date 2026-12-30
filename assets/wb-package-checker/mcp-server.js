#!/usr/bin/env node
/**
 * Local stdio MCP server for the Asset Package Checker connector.
 * Uses the repository's Python validator so CI and MCP share one source of truth.
 */
const { spawnSync } = require('node:child_process');
const path = require('node:path');

const VALIDATOR = path.resolve(__dirname, '..', '..', 'scripts', 'validate_package.py');

function send(obj) {
  process.stdout.write(JSON.stringify(obj) + '\n');
}

function runValidator(args) {
  const py = process.platform === 'win32' ? 'python' : 'python3';
  const res = spawnSync(py, [VALIDATOR, ...args], { encoding: 'utf8' });
  if (res.error) return `执行校验器失败: ${res.error.message}`;
  return ((res.stdout || '') + (res.stderr || '')).trim();
}

const TOOLS = [
  {
    name: 'validate_asset_package',
    description: 'Validate a local WorkBuddy Open Platform asset package (Skill / Expert / Connector). Returns pass/fail details and optional zip path.',
    inputSchema: {
      type: 'object',
      properties: {
        package_path: { type: 'string', description: 'Absolute path to the asset package directory' },
        asset_type: { type: 'string', enum: ['auto', 'skill', 'expert', 'connector'], description: 'Optional explicit asset type' },
        zip_output: { type: 'string', description: 'Optional zip output path; only created when validation passes' },
      },
      required: ['package_path'],
    },
  },
];

process.stdin.setEncoding('utf8');
let buffer = '';

process.stdin.on('data', (chunk) => {
  buffer += chunk;
  let idx;
  while ((idx = buffer.indexOf('\n')) !== -1) {
    const line = buffer.slice(0, idx).trim();
    buffer = buffer.slice(idx + 1);
    if (!line) continue;
    let req;
    try { req = JSON.parse(line); } catch { continue; }
    if (!req.id) continue; // notifications

    switch (req.method) {
      case 'initialize':
        send({
          jsonrpc: '2.0', id: req.id,
          result: {
            protocolVersion: '2024-11-05',
            capabilities: { tools: {} },
            serverInfo: { name: 'wb-package-checker', version: '1.0.0' },
          },
        });
        break;
      case 'tools/list':
        send({ jsonrpc: '2.0', id: req.id, result: { tools: TOOLS } });
        break;
      case 'tools/call': {
        const a = (req.params && req.params.arguments) || {};
        if (!a.package_path) {
          send({ jsonrpc: '2.0', id: req.id, error: { code: -32602, message: 'package_path is required' } });
          break;
        }
        const args = [a.package_path];
        if (a.asset_type) args.push('--type', a.asset_type);
        if (a.zip_output) args.push('--zip', a.zip_output);
        const text = runValidator(args);
        send({ jsonrpc: '2.0', id: req.id, result: { content: [{ type: 'text', text }], isError: text.includes('[FAIL]') } });
        break;
      }
      case 'ping':
        send({ jsonrpc: '2.0', id: req.id, result: {} });
        break;
      default:
        send({ jsonrpc: '2.0', id: req.id, error: { code: -32601, message: 'Method not found' } });
    }
  }
});
