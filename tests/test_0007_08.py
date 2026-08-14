from src.svc_0007_08 import Rec_0007_08, Proc_0007_08, report_0007_08
def test_total_0007_08():
    assert Rec_0007_08(1, "a", qty=3, price_cents=100).total() > 0
def test_discount_0007_08():
    r = Rec_0007_08(2, "b", qty=2, price_cents=500)
    assert Proc_0007_08().discount(r, 10) >= 0
def test_report_0007_08():
    recs = [Rec_0007_08(k, str(k), qty=k, price_cents=100) for k in range(1, 5)]
    assert "repo=0007" in report_0007_08(recs)
