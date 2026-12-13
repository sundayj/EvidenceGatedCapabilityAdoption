"""Synthetic JSONL producer: no model, credentials, network, or real CLI invocation."""
import json
from pathlib import Path
import subprocess
import sys
import time


def emit(value):
    print(json.dumps(value), flush=True)


mode = sys.argv[1]
if mode == 'child':
    time.sleep(2)
    Path('escaped-child.txt').write_text('cleanup failed')
    sys.exit(0)
if mode in ('timeout', 'orphan'):
    child = subprocess.Popen([sys.executable, __file__, 'child'])
    Path('child.pid').write_text(str(child.pid))
    emit({'type': 'turn.started'})
    if mode == 'timeout':
        time.sleep(30)
    sys.exit(0)
if mode == 'malformed':
    print('not JSON', flush=True)
    sys.exit(0)
if mode == 'negative':
    emit({'type': 'turn.failed', 'error': {'message': 'synthetic failure'}})
    sys.exit(7)
item = {'id': 'same-tool-id', 'type': 'command_execution', 'command': 'synthetic',
        'status': 'completed', 'exit_code': 0}
emit({'type': 'item.started', 'item': dict(item, status='in_progress')})
emit({'type': 'item.completed', 'item': item})
emit({'type': 'item.completed', 'item': item})
if mode != 'missing':
    emit({'type': 'turn.completed', 'usage': {'input_tokens': 10, 'cached_input_tokens': 3, 'output_tokens': 2}})
