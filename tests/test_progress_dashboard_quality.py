from pathlib import Path

ROOT = Path(__file__).parents[1]


def test_progress_dashboard_uses_local_calendar_dates_consistently():
    script = (ROOT / "backend" / "static" / "zentrix-upgrades.js").read_text(encoding="utf-8")
    assert "if(!Number.isFinite(d.getTime()))return ''" in script
    assert "const iso=localDateKey(d)" in script
    assert "localDateKey(x.date)===iso" in script
    assert "d.toISOString().slice(0,10)" not in script


def test_adaptive_coach_prioritises_recent_performance():
    script = (ROOT / "backend" / "static" / "zentrix-upgrades.js").read_text(encoding="utf-8")
    assert "const recentPractice=v.practice.slice(-30)" in script
    assert "recentPractice.forEach" in script
    assert "30 most recent saved practice attempts" in script
