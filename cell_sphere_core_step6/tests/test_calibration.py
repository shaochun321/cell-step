from pathlib import Path
import json
import subprocess
import sys


def test_calibration_smoke(tmp_path: Path):
    project_root = Path(__file__).resolve().parents[1]
    outdir = tmp_path / 'calib'
    cmd = [
        sys.executable,
        str(project_root / 'scripts' / 'calibrate_reference.py'),
        '--counts', '40,60',
        '--tension-grid', '14',
        '--pressure-grid', '700',
        '--radial-bands-grid', '3',
        '--local-pressure-grid', '70',
        '--shell-curvature-grid', '40',
        '--band-interface-grid', '16',
        '--t-end', '0.03',
        '--dt', '0.001',
        '--outdir', str(outdir),
    ]
    proc = subprocess.run(cmd, cwd=project_root, capture_output=True, text=True)
    assert proc.returncode == 0, proc.stderr

    best_path = outdir / 'best_config.json'
    csv_path = outdir / 'calibration_results.csv'
    assert best_path.exists()
    assert csv_path.exists()

    data = json.loads(best_path.read_text(encoding='utf-8'))
    assert data['tension_k'] == 14.0
    assert data['pressure_k'] == 700.0
    assert data['radial_bands'] == 3
    assert data['local_pressure_k'] == 70.0
    assert data['shell_curvature_k'] == 40.0
    assert data['band_interface_k'] == 16.0
