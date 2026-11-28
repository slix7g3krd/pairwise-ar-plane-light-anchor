import pytest
import graphics.ar_anchor as mod

CASES = [
    ("pose_time_align", (1,)),
    ("light_probe_update", (1,)),
    ("plane_ownership_arbitrate", (1,)),
    ("camera_param_sync", (1,)),
    ("relocalize_anchor_migrate", (1,)),
    ("drift_correct", (1,)),
    ("load_ar_plane", (1,)),
    ("detect_plane", (1,)),
    ("anchor_object", (1,)),
    ("present_ar", (1,)),
    ("validate_ar", (1,)),
    ("metrics_ar", (1,)),
    ("audit_ar", (1,)),
    ("fallback_ar", (1,)),
    ("determinism_ar", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
