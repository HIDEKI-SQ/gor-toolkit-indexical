from src.indexical_bridge.metrics import compute_Q2, compute_Q4

def test_metrics_trivial():
    skel = {"nodes":[{"id":"S1"},{"id":"S2"},{"id":"S3"}]}
    anchors = {"transition":[{"position":"S1"},{"position":"S3"}]}
    assert 0 < compute_Q2(skel, anchors) <= 1
    assert compute_Q4(skel, anchors) > 0
