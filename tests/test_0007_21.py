from src.svc_0007_21 import Rec_0007_21, Proc_0007_21, report_0007_21
def test_total_0007_21():
    assert Rec_0007_21(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0007_21():
    r = Rec_0007_21(2, "b", qty=2, price_cents=500)
    assert Proc_0007_21().discount(r, 10) >= 0
def test_report_0007_21():
    recs = [Rec_0007_21(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0007" in report_0007_21(recs)
