"""Dec 18 2026 lottery rules: pure functions, no network, no secrets."""
from __future__ import annotations
def nbdb_option_fee(contracts:int)->float:
    if contracts<=0: return 0.0
    return round(max(6.25,0.95*contracts),2)
def half_size_contracts(cash_cad:float,premium_usd:float,usd_cad:float,max_fraction:float=0.5)->int:
    if premium_usd<=0 or usd_cad<=0: return 0
    budget=cash_cad*max_fraction
    per=premium_usd*100*usd_cad
    n=int(budget//per)
    while n>0 and n*per+nbdb_option_fee(n)>budget: n-=1
    return n
def limit_price(bid:float,ask:float)->float|None:
    """Never use last trade. Limit at ask only if spread sane; else None=walk."""
    if bid<=0 or ask<=0 or ask<bid: return None
    mid=(bid+ask)/2
    if mid>0 and (ask-bid)/mid>0.25: return None
    return round(ask,2)
def move_already_happened(month_pct:float,day_pct:float=0.0)->bool:
    return month_pct>30 or day_pct>8
def earnings_block(days_to_earnings:int|None,optimistic:bool=False)->bool:
    return days_to_earnings is not None and 0<=days_to_earnings<=3 and optimistic
def iv_crush_dip(iv_before:float,iv_now:float,price_holds_support:bool,breadth_positive:bool)->bool:
    return iv_before>0 and iv_now<=iv_before*0.85 and price_holds_support and breadth_positive
def verdict(month_pct,day_pct,days_to_earnings,optimistic,bid,ask):
    if move_already_happened(month_pct,day_pct): return "WALK move already happened"
    if earnings_block(days_to_earnings,optimistic): return "WALK earnings optimistic"
    if limit_price(bid,ask) is None: return "WALK no live bid/ask or spread wide"
    return "GO only at limit, half size, breadth confirm"
