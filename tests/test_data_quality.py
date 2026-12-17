import sys
from pathlib import Path
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))

def test_dataset_integrity():
    df=pd.read_csv(ROOT/'data'/'marketing_funnel.csv')
    assert len(df)==1500
    assert df.visitor_id.is_unique
    assert df[['visitor_id','event_date','channel','campaign','device','variant']].notna().all().all()
    assert set(df.variant.unique())=={'A','B'}
    assert (df.purchases<=df.leads).all()
    assert (df.leads<=df.clicks).all()
    assert (df.clicks<=df.impressions).all()
    assert (df.ad_cost>=0).all()
    assert (df.revenue>=0).all()
