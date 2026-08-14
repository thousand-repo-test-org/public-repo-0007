from src.svc_0007_05 import Rec_0007_05, Proc_0007_05, report_0007_05
def test_total_0007_05():
    assert Rec_0007_05(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0007_05():
    r = Rec_0007_05(2, "b", qty=2, price_cents=500)
    assert Proc_0007_05().discount(r, 10) >= 0
def test_report_0007_05():
    recs = [Rec_0007_05(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0007" in report_0007_05(recs)
