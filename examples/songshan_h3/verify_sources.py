"""Check adopted source files without importing Triton or querying GPUs."""
import ast,hashlib,json
from pathlib import Path
root=Path(__file__).resolve().parent
config=json.loads((root/'selected_kernels.json').read_text())
for relative,expected in config['files'].items():
    path=root/relative
    assert hashlib.sha256(path.read_bytes()).hexdigest()==expected,relative
    if path.suffix=='.py': ast.parse(path.read_text())
assert config['kernels']['128']['block_size_n']==16
assert config['kernels']['64']['block_size_n']==32
assert all(row['block_size_m']==128 for row in config['kernels'].values())
print('H3_SELECTED_ATTENTION_SOURCE_CHECK_PASS; no GPU compilation or inference performed')
